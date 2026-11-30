#!/usr/bin/env python3
"""Markdown -> PDF study-guide converter for EXAM_PREPARATION.

Usage: python3 md2pdf.py input.md output.pdf [title]

Handles: #/##/### headings, bold/italic/inline-code, tables, fenced code
blocks, blockquotes, ordered/unordered lists, horizontal rules, <details>
collapsible blocks (rendered as a bordered note), and unicode math via
DejaVu fonts.
"""
import re
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
pdfmetrics.registerFont(TTFont("DejaVu", f"{FONT_DIR}/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", f"{FONT_DIR}/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DejaVu-Mono", f"{FONT_DIR}/DejaVuSansMono.ttf"))
pdfmetrics.registerFont(TTFont("DejaVu-Mono-Bold", f"{FONT_DIR}/DejaVuSansMono-Bold.ttf"))
pdfmetrics.registerFontFamily(
    "DejaVu", normal="DejaVu", bold="DejaVu-Bold",
    italic="DejaVu", boldItalic="DejaVu-Bold",
)

ACCENT = colors.HexColor("#1a5276")
ACCENT_LIGHT = colors.HexColor("#d6eaf8")
UNIT_BAR = colors.HexColor("#1a5276")
REMINDER = colors.HexColor("#1e8449")


def build_styles():
    ss = getSampleStyleSheet()
    s = {}
    s["title"] = ParagraphStyle(
        "title", parent=ss["Title"], fontName="DejaVu-Bold", fontSize=20,
        textColor=ACCENT, spaceAfter=4 * mm, leading=24,
    )
    s["h1"] = ParagraphStyle(
        "h1", parent=ss["Heading1"], fontName="DejaVu-Bold", fontSize=15,
        textColor=ACCENT, spaceBefore=7 * mm, spaceAfter=3 * mm, leading=19,
    )
    s["h2"] = ParagraphStyle(
        "h2", parent=ss["Heading2"], fontName="DejaVu-Bold", fontSize=12.5,
        textColor=colors.HexColor("#117a65"), spaceBefore=5 * mm,
        spaceAfter=2 * mm, leading=16,
    )
    s["h3"] = ParagraphStyle(
        "h3", parent=ss["Heading3"], fontName="DejaVu-Bold", fontSize=11,
        textColor=ACCENT, spaceBefore=4 * mm, spaceAfter=2 * mm, leading=14,
    )
    s["body"] = ParagraphStyle(
        "body", parent=ss["BodyText"], fontName="DejaVu", fontSize=9.5,
        leading=13.5, alignment=TA_JUSTIFY, spaceAfter=2 * mm,
    )
    s["bullet"] = ParagraphStyle(
        "bullet", parent=s["body"], leftIndent=5 * mm, bulletIndent=2 * mm,
        spaceAfter=1.2 * mm, alignment=TA_JUSTIFY,
    )
    s["quote"] = ParagraphStyle(
        "quote", parent=s["body"], leftIndent=6 * mm, rightIndent=4 * mm,
        textColor=colors.HexColor("#555555"), fontName="DejaVu",
        borderWidth=0, borderPadding=0, spaceBefore=1 * mm, spaceAfter=2 * mm,
    )
    s["code"] = ParagraphStyle(
        "code", fontName="DejaVu-Mono", fontSize=8.5, leading=11.5,
        backColor=colors.HexColor("#f4f6f7"), borderWidth=0.5,
        borderColor=colors.HexColor("#d5dbdb"), borderPadding=6,
        spaceBefore=1.5 * mm, spaceAfter=2.5 * mm,
    )
    s["unit"] = ParagraphStyle(
        "unit", parent=ss["Heading2"], fontName="DejaVu-Bold", fontSize=12.5,
        textColor=colors.white, backColor=UNIT_BAR, borderPadding=(5, 6, 5, 6),
        spaceBefore=5 * mm, spaceAfter=2.5 * mm, leading=16,
    )
    s["label"] = ParagraphStyle(
        "label", parent=s["body"], fontName="DejaVu-Bold", fontSize=9.5,
        textColor=ACCENT, spaceBefore=1.5 * mm, spaceAfter=0.8 * mm,
    )
    s["remember"] = ParagraphStyle(
        "remember", parent=s["body"], fontName="DejaVu", fontSize=9.5,
        textColor=REMINDER, backColor=colors.HexColor("#e9f7ef"),
        borderPadding=(4, 6, 4, 6), spaceBefore=1 * mm, spaceAfter=3 * mm,
    )
    s["cell"] = ParagraphStyle(
        "cell", fontName="DejaVu", fontSize=8.5, leading=11,
    )
    s["cell_b"] = ParagraphStyle(
        "cell_b", fontName="DejaVu-Bold", fontSize=8.5, leading=11,
    )
    return s


def inline(text: str) -> str:
    """Convert inline markdown to reportlab-escaped HTML-ish markup."""
    t = escape(text)
    t = re.sub(r"`([^`]+)`", r'<font name="DejaVu-Mono">\1</font>', t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", t)
    t = re.sub(r"&lt;details&gt;.*?&lt;/details&gt;", "", t, flags=re.S)
    return t


def parse_table(lines, i, styles):
    rows = []
    while i < len(lines) and lines[i].strip().startswith("|"):
        raw = lines[i].strip().strip("|")
        cells = [c.strip() for c in raw.split("|")]
        if not all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c):
            rows.append(cells)
        i += 1
    if not rows:
        return None, i
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    data = []
    for ri, row in enumerate(rows):
        st = styles["cell_b"] if ri == 0 else styles["cell"]
        data.append([Paragraph(inline(c) if c else " ", st) for c in row])
    tbl = Table(data, colWidths=[None] * ncol, repeatRows=1)
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "DejaVu-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#aab7b8")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, ACCENT_LIGHT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    tbl.setStyle(TableStyle(style_cmds))
    return tbl, i


def md_to_flowables(md: str, styles):
    lines = md.split("\n")
    out = []
    i = 0
    n = len(lines)
    list_buf = []
    list_type = None

    def flush_list():
        nonlocal list_buf, list_type
        if list_buf:
            items = [ListItem(Paragraph(inline(x), styles["bullet"]), leftIndent=6 * mm)
                     for x in list_buf]
            out.append(ListFlowable(
                items, bulletType="1" if list_type == "ol" else "bullet",
                start="1", leftIndent=6 * mm,
                bulletFontName="DejaVu", bulletFontSize=9,
            ))
            out.append(Spacer(1, 1.5 * mm))
        list_buf, list_type = [], None

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # details/summary blocks -> bordered note
        if stripped.startswith("<details>"):
            flush_list()
            block = []
            i += 1
            while i < n and not lines[i].strip().startswith("</details>"):
                if lines[i].strip().startswith("<summary>"):
                    i += 1
                    continue
                block.append(lines[i])
                i += 1
            i += 1  # skip </details>
            out.append(Paragraph(inline("<b>Answer key (self-check)</b>"), styles["label"]))
            for bl in block:
                if bl.strip():
                    out.append(Paragraph(inline(bl.strip()), styles["quote"]))
            out.append(Spacer(1, 2 * mm))
            continue

        if stripped.startswith("```"):
            flush_list()
            i += 1
            block = []
            while i < n and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            i += 1
            out.append(Preformatted("\n".join(block), styles["code"]))
            continue

        if re.fullmatch(r"-{3,}", stripped) or re.fullmatch(r"\*{3,}", stripped):
            flush_list()
            out.append(HRFlowable(width="100%", thickness=0.8, color=ACCENT,
                                  spaceBefore=2 * mm, spaceAfter=2 * mm))
            i += 1
            continue

        if stripped.startswith("#"):
            flush_list()
            m = re.match(r"(#{1,4})\s+(.*)", stripped)
            level, text = len(m.group(1)), m.group(2)
            if level == 1 and not out:
                out.append(Paragraph(inline(text), styles["title"]))
            elif level == 1:
                out.append(PageBreak())
                out.append(Paragraph(inline(text), styles["h1"]))
            elif level == 2:
                if re.match(r"UNIT \d+", text):
                    out.append(Paragraph(inline(text), styles["unit"]))
                else:
                    out.append(Paragraph(inline(text), styles["h2"]))
            elif level == 3:
                out.append(Paragraph(inline(text), styles["h3"]))
            else:
                out.append(Paragraph(inline(text), styles["h3"]))
            i += 1
            continue

        if stripped.startswith("|"):
            flush_list()
            tbl, i = parse_table(lines, i, styles)
            if tbl:
                out.append(tbl)
                out.append(Spacer(1, 3 * mm))
            continue

        if stripped.startswith(">"):
            flush_list()
            out.append(Paragraph(inline(stripped.lstrip("> ").strip()), styles["quote"]))
            i += 1
            continue

        m = re.match(r"^(\d+)\.\s+(.*)", stripped)
        if m:
            if list_type not in (None, "ol"):
                flush_list()
            list_type = "ol"
            list_buf.append(m.group(2))
            i += 1
            continue

        if stripped.startswith("- ") or stripped.startswith("* "):
            if list_type not in (None, "ul"):
                flush_list()
            list_type = "ul"
            list_buf.append(stripped[2:])
            i += 1
            continue

        if not stripped:
            flush_list()
            i += 1
            continue

        flush_list()

        # Special label paragraphs
        if re.match(r"\*\*(Explanation|Example|Remember|Formula|Key point)", stripped):
            if re.match(r"\*\*Remember", stripped):
                txt = re.sub(r"^\*\*Remember:\*\*", "", stripped).strip()
                out.append(Paragraph("<b>Remember:</b> " + inline(txt), styles["remember"]))
            else:
                out.append(Paragraph(inline(stripped), styles["label"]))
            i += 1
            continue

        out.append(Paragraph(inline(stripped), styles["body"]))
        i += 1

    flush_list()
    return out


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    src, dest = sys.argv[1], sys.argv[2]
    with open(src, encoding="utf-8") as f:
        md = f.read()
    styles = build_styles()
    doc = SimpleDocTemplate(
        dest, pagesize=A4,
        leftMargin=18 * mm, rightMargin=18 * mm,
        topMargin=16 * mm, bottomMargin=16 * mm,
        title="MTH 201 Study Guide",
        author="EXAM_PREPARATION",
    )
    story = md_to_flowables(md, styles)

    def footer(canvas, d):
        canvas.saveState()
        canvas.setFont("DejaVu", 7.5)
        canvas.setFillColor(colors.HexColor("#7f8c8d"))
        canvas.drawString(18 * mm, 10 * mm, "EXAM_PREPARATION · MTH 201 · Daily Exam Preparation System")
        canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {canvas.getPageNumber()}")
        canvas.restoreState()

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(f"Wrote {dest}")


if __name__ == "__main__":
    main()
