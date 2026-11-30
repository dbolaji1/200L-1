# MTH 201 — Day 01 Learning Guide
## Mathematical Methods I · Module 1: Real-Valued Functions, Limits & Continuity

| | |
|---|---|
| **Session** | Day 01 — Learning (Mode A) |
| **Date** | 30 November 2026 |
| **Examination** | Saturday, 5 December 2026 |
| **Units covered** | UNIT 001 – UNIT 040 |
| **Course source** | `MTH 201/Mathematical Methods - MTH201.pdf` (Study Session 1), `Week 1 REVIEW OF REAL VALUED FUNCTIONS OF ONE VARIABLE.pdf`, `Week 1_ Real-Valued Functions of a Real Variable.pdf`, Full Course Summary |
| **Difficulty** | Beginner → Foundation |

---

## How to Use This Guide

1. Work through the units **in order**. Each unit teaches exactly one idea.
2. For every unit: read the **Explanation**, study the **Example**, then cover the page and repeat the **Remember** line from memory.
3. Formulas are shown with a plain-English key for every symbol.
4. Finish with the **Day 01 Self-Check** at the end. Mark yourself honestly — your answers feed the progress file.

---

## Course Map — MTH 201 Learning Programme (300 Units)

| Module | Topic | Units | Status |
|---|---|---|---|
| **1** | Real-Valued Functions, Limits & Continuity | 001 – 040 | ← **Today** |
| 2 | Differentiation & Integration Techniques | 041 – 095 | Not started |
| 3 | Mean Value Theorem, Rolle's Theorem & Extrema | 096 – 135 | Not started |
| 4 | Taylor & Maclaurin Series / Expansion of Functions | 136 – 170 | Not started |
| 5 | Functions of Several Variables & Partial Derivatives | 171 – 215 | Not started |
| 6 | Lagrange Multipliers | 216 – 238 | Not started |
| 7 | Linear Approximations & Differentials | 239 – 256 | Not started |
| 8 | Line Integrals | 257 – 276 | Not started |
| 9 | Multiple Integrals (Double & Triple) | 277 – 300 | Not started |

> **Note on scope:** The official course text (`Mathematical Methods - MTH201.pdf`) has 9 study sessions; weekly slides cover the same ground plus extra practice (integration by parts, extremum calculations, trigonometric identities). The 300-unit allocation above follows the official session structure. Units marked **[Supplementary]** are standard results that the course text assumes but does not state explicitly — they are flagged so you know they are not quoted from your lecture notes.

---

# SECTION A — FUNCTIONS (Units 001 – 013)

---

## UNIT 001 — What Is a Real-Valued Function?

**Explanation:**
A **function** is a rule that takes an input number and assigns it exactly **one** output number. "Real-valued" simply means the output is a real number (something on the number line). If the rule is called *f* and the input is *x*, we write the output as **f(x)** — read "f of x".

The set of allowed inputs is the **domain**; the outputs produced are the **range**.

**Example:**
f(x) = 3x + 2. Input x = 4 gives f(4) = 3(4) + 2 = 14. Every allowed input gives exactly one answer, so f is a function. The rule "each person has two parents" is **not** a function from people to people (a person has two parents, not one).

**Remember:**
A function gives **one and only one** output for each allowed input — if you ever get two outputs for one input, it is not a function.

---

## UNIT 002 — Domain, Codomain and Range

**Explanation:**
- **Domain** — the set of all inputs the function accepts (written D).
- **Codomain** — the set the outputs are declared to live in (written R in your course notes: f: D → R).
- **Range** — the set of outputs *actually produced*: f(D) = {y | y = f(x) for some x in D}.

**Example:**
f(x) = √x defined on the real numbers. Domain = x ≥ 0 (you cannot take the square root of a negative real number). Range = y ≥ 0. The codomain might be "all real numbers", but the range is only the non-negative ones.

**Remember:**
Domain = what you may **put in**; range = what actually **comes out**. The range is always a subset of the codomain.

---

## UNIT 003 — Function Notation and Evaluation

**Explanation:**
f(x) is a name for the output. To **evaluate** means to substitute a specific number for x and simplify. The expression inside f( ) is the input slot — replace *every* x in the rule with the input.

**Example:**
f(x) = x² − 5x + 1.
- f(2) = 2² − 5(2) + 1 = 4 − 10 + 1 = **−5**
- f(−1) = (−1)² − 5(−1) + 1 = 1 + 5 + 1 = **7**
- f(a) = a² − 5a + 1 (input can be a symbol, not just a number)

**Remember:**
f(2) is a **number**, not a multiplication — substitute first, simplify second, and watch your sign rules when the input is negative.

---

## UNIT 004 — Three Representations of a Function

**Explanation:**
Every function can be shown in three ways:
1. **Formula/equation** — e.g. f(x) = 2x + 1 (compact, good for algebra).
2. **Graph** — points (x, f(x)) plotted on a plane (shows shape, max/min, continuity at a glance).
3. **Table** — rows of input/output pairs (good for data and numerical patterns).

**Example:**
The same rule f(x) = x² for x ∈ {−2, −1, 0, 1, 2} appears as: formula `f(x)=x²`; table of pairs (−2,4), (−1,1), (0,0), (1,1), (2,4); and a parabola on a graph.

**Remember:**
Three faces, one function — a question may switch representation (graph → formula) and that is still the **same** function.

---

## UNIT 005 — Main Function Families in This Course

**Explanation:**
You will meet these families repeatedly:
- **Polynomial:** f(x) = aₙxⁿ + … + a₁x + a₀ (e.g. 3x⁴ − 2x + 7). Defined everywhere, smooth, no gaps.
- **Rational:** ratio of two polynomials, p(x)/q(x). Undefined where q(x) = 0.
- **Exponential:** aˣ (e.g. eˣ). Always positive, grows fast.
- **Logarithmic:** log_a(x) or ln x. Only defined for x > 0.
- **Trigonometric:** sin x, cos x, tan x, etc. Periodic (repeat in cycles).

**Example:**
R(x) = (x + 1)/(x − 3) is undefined at x = 3, so its domain excludes 3. p(x) = x² + 1 is a polynomial — domain is all real numbers.

**Remember:**
Know the **natural domain** of each family: rationals break where the denominator is zero, logs need positive inputs, polynomials never break.

---

## UNIT 006 — Even and Odd Functions (Symmetry)

**Explanation:**
- **Even:** f(−x) = f(x) for every x in the domain. The graph is symmetric about the **y-axis** (mirror left–right).
- **Odd:** f(−x) = −f(x). The graph is symmetric about the **origin** (rotate 180°).
- If neither holds, the function has **no symmetry**.

**Example:**
- f(x) = x² is even: (−3)² = 9 = 3². ✓
- f(x) = x³ is odd: (−2)³ = −8 = −(2³). ✓
- f(x) = x² + x is neither: (−1)² + (−1) = 0 ≠ 1² + 1 = 2, and ≠ −2 either.

**Remember:**
Even → **y-axis** mirror; Odd → **origin** rotation. Test it algebraically with f(−x) — never guess from a sketch alone.

---

## UNIT 007 — Testing Symmetry — Worked Drill

**Explanation:**
The systematic test: replace x by (−x), simplify, then compare with f(x) and −f(x).

**Example:**
Test f(x) = (x⁴ + cos x)/(x² + 1):
1. f(−x) = ((−x)⁴ + cos(−x))/((−x)² + 1) = (x⁴ + cos x)/(x² + 1) = f(x).
2. Since cos(−x) = cos x (cosine is even) and x⁴, x² are even, f is **even**.

Test g(x) = x³ + sin x:
g(−x) = −x³ + (−sin x) = −(x³ + sin x) = −g(x) → **odd** (odd + odd = odd).

**Remember:**
Even + even = even; odd + odd = odd; but **even + odd is usually neither** — check term by term before combining.

---

## UNIT 008 — Transformations: Translations and Reflections

**Explanation:**
Starting from a basic graph y = f(x):
- **f(x) + k** — shift **up** by k (k > 0).
- **f(x) − k** — shift **down** by k.
- **f(x − h)** — shift **right** by h (the change is "x minus something").
- **f(x + h)** — shift **left** by h.
- **−f(x)** — reflect across the **x-axis**.
- **f(−x)** — reflect across the **y-axis**.

**Example:**
y = (x − 2)² + 3 is y = x² moved **right 2, up 3**. Its vertex moves from (0,0) to (2,3).

**Remember:**
Horizontal changes act "inside" and feel **backwards** (x − 2 goes right); vertical changes act "outside" and feel **normal** ( + 3 goes up).

---

## UNIT 009 — Stretches and Compressions

**Explanation:**
- **a·f(x)** with |a| > 1: vertical **stretch** by factor a; 0 < |a| < 1: vertical **compression**.
- **f(bx)** with |b| > 1: horizontal **compression** by factor 1/b; 0 < |b| < 1: horizontal **stretch** by factor 1/b.
- If a < 0 or b < 0 the stretch comes with a reflection.

**Example:**
y = 2 sin x is the sine wave with twice the height (amplitude 2). y = sin(3x) completes a cycle in 2π/3 instead of 2π — it is squeezed horizontally.

**Remember:**
Vertical factor acts on the **whole function**; horizontal factor acts on **x** — and horizontal factors work as **reciprocals**.

---

## UNIT 010 — Arithmetic of Functions

**Explanation:**
Given f, g: D → R, the course defines:
- (f ± g)(x) = f(x) ± g(x)
- (f·g)(x) = f(x)·g(x)
- (f/g)(x) = f(x)/g(x), **only where g(x) ≠ 0**

**Example:**
f(x) = x + 1, g(x) = x − 1.
- (f + g)(x) = 2x
- (f·g)(x) = (x+1)(x−1) = x² − 1
- (f/g)(x) = (x+1)/(x−1), domain excludes x = 1

**Remember:**
Sums, products and quotients of functions act **pointwise** — do the operation to the outputs at each x, and **delete where the denominator is zero**.

---

## UNIT 011 — Composite Functions (g ∘ f)

**Explanation:**
**Composition** chains two functions: first f acts, then g acts on the result.
**(g ∘ f)(x) = g(f(x))**.
For this to work, the outputs of f must be acceptable inputs of g: **f(D) ⊆ E** (the range of f sits inside the domain of g).

**Example:**
f(x) = x + 3, g(x) = x².
(g ∘ f)(x) = g(x + 3) = (x + 3)².
(f ∘ g)(x) = f(x²) = x² + 3.
Notice: (g ∘ f) ≠ (f ∘ g) — order matters!

**Remember:**
Composition means **"plug the whole first function into the second"**, and it is **not commutative**: g∘f and f∘g are different functions in general.

---

## UNIT 012 — Domain of a Composite Function

**Explanation:**
To find the domain of g(f(x)):
1. Start with the domain of f.
2. Remove any x where f(x) lands outside the domain of g.
3. Simplify.

**Example:**
f(x) = √x (domain x ≥ 0), g(x) = 1/x (domain x ≠ 0).
(g ∘ f)(x) = 1/√x. We need x ≥ 0 (for √x) **and** √x ≠ 0 (for 1/√x), so domain = **x > 0**.

**Remember:**
The composite's domain can be **smaller** than f's domain — always check that the **inner output** is legal for the **outer function**.

---

## UNIT 013 — Inverse Functions and Preimages

**Explanation:**
For y in the range, the **preimage** is the set f⁻¹(y) = {x | f(x) = y}. This set may be:
1. **empty** (y never occurs),
2. **contain several elements** (f is not one-to-one),
3. **contain exactly one element** for every y in the range — then f has an **inverse function** f⁻¹ that undoes f: f⁻¹(f(x)) = x.

A function has an inverse ⇔ it is **one-to-one** (each output comes from exactly one input).

**Example:**
f(x) = x² on all of ℝ: preimage of 4 is {−2, 2} — two elements, so no inverse function. Restrict to x ≥ 0: then f⁻¹(y) = √y exists.

**Remember:**
f⁻¹(y) as a **set** always makes sense; f⁻¹ as a **function** exists only when every preimage has exactly **one** element (one-to-one f).

---

# SECTION B — LIMITS (Units 014 – 027)

---

## UNIT 014 — The Idea of a Limit

**Explanation:**
"The limit of f(x) as x approaches c is L" (written lim_{x→c} f(x) = L) means: as x gets **arbitrarily close** to c (without necessarily equaling c), f(x) gets **arbitrarily close** to L. The limit concerns **behaviour near c**, not the value **at** c — f(c) may not even exist.

**Example:**
f(x) = (x² − 4)/(x − 2) is undefined at x = 2, but for x ≠ 2 it equals x + 2, so lim_{x→2} f(x) = 4. Compare: g(x) = (x² − 4)/(x − 2) for x ≠ 2 and g(2) = 0 — still lim_{x→2} g(x) = 4, because the limit ignores the point itself.

**Remember:**
A limit is about **approaching**, not **arriving** — the value AT c never determines the limit; only values AROUND c do.

---

## UNIT 015 — Accumulation Points (Why 0 < |x − c| < δ)

**Explanation:**
In the formal definition, c must be an **accumulation point** of the domain D: every neighbourhood of c contains points of D **other than c itself**. This guarantees there are points to "approach" c from. The condition **0 < |x − c|** in the definition means x is close to c but **x ≠ c** — precisely the "deleted neighbourhood" idea.

**Example:**
For D = ℝ, every real c is an accumulation point. For D = the integers, no point is an accumulation point (gaps of size 1) — so limits at integers in that domain are not defined by this definition.

**Remember:**
"0 < |x − c|" = **deleted** neighbourhood: x is near c but never equal to c. And there must always be points of the domain **around** c to approach from.

---

## UNIT 016 — The ε–δ Definition of a Limit

**Explanation:**
Formal definition (from your course text): lim_{x→c} f(x) = L means:

> for every ε > 0 there exists a δ > 0 such that |f(x) − L| < ε whenever x ∈ D and 0 < |x − c| < δ.

In words: **you** name any tolerance ε around L; I must find a tolerance δ around c so that every (allowed) x within δ of c produces an f(x) within ε of L. ε is the **output** error, δ is the **input** window.

**Example:**
Prove lim_{x→3} (2x + 1) = 7. |(2x+1) − 7| = |2x − 6| = 2|x − 3|. If we force |x − 3| < ε/2, then |f(x) − 7| < ε. So choose δ = ε/2. ✓

**Remember:**
ε comes **first**, δ depends on it: ∀ε>0 ∃δ>0 — the challenger picks ε, you must answer with a working δ.

---

## UNIT 017 — Uniqueness of a Limit

**Explanation:**
**Theorem 1.0 (course text):** If lim_{x→c} f(x) = L exists, then L is **unique** — f can have only one limit at c.

**Example:**
Suppose someone claims lim_{x→0} sin(1/x) equals both 1 and −1 — that would contradict uniqueness, so the claim itself signals the limit **does not exist** (in fact it oscillates).

**Remember:**
A limit, when it exists, has **exactly one value** — two different candidate answers are automatic proof that the limit fails to exist.

---

## UNIT 018 — Limit Laws: Sums, Differences and Constants

**Explanation:**
**Theorem 1.4 (Arithmetic):** if lim f(x) = L and lim g(x) = M (same point c), then:
1. lim [f + g] = L + M
2. lim [f − g] = L − M
3. lim [f·g] = L·M
4. lim [k·f] = k·L for constant k
5. lim [f/g] = L/M, provided **M ≠ 0**

**Example:**
lim_{x→2} (3x² − 5) = 3·(lim x)² − 5 = 3·4 − 5 = **7**, using laws 3, 4 and 1 together.

**Remember:**
Limits pass **through** algebra — but division needs the **denominator's limit to be non-zero**.

---

## UNIT 019 — Applying the Limit Laws Step by Step

**Explanation:**
Combine the laws with the basic limits (next units) to peel complex expressions apart layer by layer. Always check first that each piece's limit exists.

**Example:**
lim_{x→1} (x³ + 2x)/(x + 3):
- numerator → 1³ + 2(1) = 3 (sum/product laws)
- denominator → 1 + 3 = 4 ≠ 0
- quotient law → **3/4**

**Remember:**
Split, evaluate each piece, recombine — and only use the **quotient law when the bottom's limit is not zero**.

---

## UNIT 020 — Pinching (Squeeze) Theorem

**Explanation:**
**Theorem 1.5 (course text):** if f(x) ≤ g(x) ≤ h(x) for all x ≠ c near c, and lim_{x→c} f(x) = lim_{x→c} h(x) = L, then **lim_{x→c} g(x) = L**. The middle function is "pinched" to the same limit as its upper and lower bounds.

**Example:**
For x ≠ 0: −x² ≤ x² sin(1/x) ≤ x². Both bounds → 0 as x → 0, so lim_{x→0} x² sin(1/x) = 0 — even though sin(1/x) itself oscillates wildly.

**Remember:**
To use the squeeze theorem you need **both bounds** converging to the **same** value — sandwich the troublesome function between two well-behaved ones.

---

## UNIT 021 — Basic Limits (Course List)

**Explanation:**
From the course text, limits you should know instantly:
1. lim_{x→c} k = k (constant)
2. lim_{x→c} x = c
3. lim_{x→c} |x| = |c|
4. lim_{x→c} √x = √c (for c in the domain)
5. lim_{x→c} p(x) = p(c) for any **polynomial** p
6. lim_{x→c} R(x) = R(c) for any **rational** R, provided R(c) is defined (denominator ≠ 0)

**Example:**
lim_{x→4} √x = 2; lim_{x→−1} (5x + 3) = 5(−1) + 3 = −2; lim_{x→2} (x²+1)/(x+3) = 5/5 = 1.

**Remember:**
Polynomials and (defined) rational functions can be evaluated by **direct substitution** — the limit is just the function value.

---

## UNIT 022 — Limits of Polynomials

**Explanation:**
Because a polynomial is built from sums and products of x and constants, the limit laws give lim_{x→c} p(x) = p(c) for every real c. There are no denominators and no square roots, so **nothing can break**.

**Example:**
lim_{x→−2} (4x³ − x + 9) = 4(−8) − (−2) + 9 = −32 + 2 + 9 = **−21**.

**Remember:**
Polynomials are "limit-safe" everywhere: **substitute and simplify**, no analysis needed.

---

## UNIT 023 — Limits of Rational Functions

**Explanation:**
For R(x) = p(x)/q(x): if q(c) ≠ 0, substitute directly (Unit 021, item 6). If q(c) = 0 and p(c) ≠ 0, the limit does not exist (the function blows up). If **both are zero**, you must simplify first — factor and cancel, or rationalize — because 0/0 is an **indeterminate form**, not an answer.

**Example:**
lim_{x→2} (x² − 4)/(x − 2): both parts → 0. Factor: (x−2)(x+2)/(x−2) = x + 2 for x ≠ 2. Limit = 2 + 2 = **4**.

**Remember:**
Direct substitution works unless the denominator vanishes; **0/0 means "simplify first"**, never "undefined = no limit".

---

## UNIT 024 — Standard Trigonometric Limits

**Explanation:**
Two limits carry all trigonometric limit problems (angles in **radians**):
- **lim_{x→0} sin x / x = 1**
- **lim_{x→0} (1 − cos x)/x = 0**

They follow from the squeeze theorem using the geometric inequality sin x < x < tan x for 0 < x < π/2 (extend by symmetry).

**Example:**
lim_{x→0} sin(5x)/x = 5 · lim_{x→0} sin(5x)/(5x) = 5 · 1 = **5** (multiply and divide by 5 to match the argument).

**Remember:**
Make the **bottom match the angle** of the sine (multiply/divide by the constant) — then the limit is that constant times 1.

---

## UNIT 025 — Sequential Characterization of Limits

**Explanation:**
**Theorem 1.1 (course text):** lim_{x→c} f(x) = L **if and only if** for every sequence (sₙ) in D with sₙ → c and sₙ ≠ c, we have f(sₙ) → L. This lets you **disprove** a limit with a single bad sequence.

**Example:**
To show lim_{x→0} sin(1/x) does not exist: take sₙ = 1/(nπ) → 0, then sin(1/sₙ) = sin(nπ) = 0 → 0; take tₙ = 1/((2n + ½)π) → 0, then sin(1/tₙ) = 1 → 1. Two sequences, two different results ⇒ limit does not exist.

**Remember:**
Sequences give a **litmus test**: one sequence failing to converge to L, or two sequences converging differently, **kills** the limit.

---

## UNIT 026 — When a Limit Does Not Exist

**Explanation:**
Common failure patterns:
1. **One-sided disagreement** — left limit ≠ right limit (Unit 030).
2. **Oscillation** — the value keeps wiggling (e.g. sin(1/x) near 0).
3. **Divergence to infinity** — e.g. lim_{x→0} 1/x² = +∞ (grows without bound; the limit "does not exist" as a real number).

**Example:**
f(x) = |x|/x: right limit = 1, left limit = −1 → two-sided limit does not exist at 0.

**Remember:**
"Does not exist" is a legitimate answer — know **which** pattern caused it (oscillation, blow-up, or side disagreement).

---

## UNIT 027 — Evaluating Limits: A Worked Toolkit

**Explanation:**
Strategy order for exam problems:
1. **Direct substitution** (polynomials, defined rationals).
2. If 0/0: **factor & cancel** or **rationalize** (conjugates).
3. Trig form: **match the angle** (Unit 024).
4. Fractions with x → ∞: divide top and bottom by the **highest power of x**.
5. Still stuck: **squeeze theorem** or **sequences**.

**Example:**
lim_{x→0} (√(x + 4) − 2)/x: multiply by conjugate:
(√(x+4) − 2)(√(x+4) + 2) / [x(√(x+4) + 2)] = (x + 4 − 4)/[x(√(x+4) + 2)] = 1/(√(x+4) + 2) → 1/4.

**Remember:**
0/0 is an **invitation to simplify**, not a dead end — factor, rationalize, or match the form until substitution becomes legal.

---

# SECTION C — ONE-SIDED LIMITS (Units 028 – 030)

---

## UNIT 028 — The Right-Hand Limit

**Explanation:**
The **right-hand limit** lim_{x→c⁺} f(x) = L means f(x) gets close to L when x approaches c **from values greater than c**: for every ε > 0 there is δ > 0 with |f(x) − L| < ε whenever **c < x < c + δ** (course definition). Written also as x → c⁺ or x → c + 0.

**Example:**
For the floor-like function f(x) = ⌊x⌋ near x = 1: as x → 1⁺ (e.g. 1.1, 1.01, 1.001) f(x) = 1, so lim_{x→1⁺} f(x) = 1.

**Remember:**
x → c⁺ means **only the right side** (x > c); the definition uses the window c < x < c + δ.

---

## UNIT 029 — The Left-Hand Limit

**Explanation:**
The **left-hand limit** lim_{x→c⁻} f(x) = M means f(x) approaches M as x approaches c **from below**: for every ε > 0 there is δ > 0 with |f(x) − M| < ε whenever **c − δ < x < c**.

**Example:**
Same floor function at x = 1: as x → 1⁻ (0.9, 0.99, 0.999) f(x) = 0, so lim_{x→1⁻} f(x) = 0. Left and right disagree (Unit 030!).

**Remember:**
x → c⁻ means **only the left side** (x < c); window c − δ < x < c.

---

## UNIT 030 — Two-Sided Limit Exists iff Both Sides Agree

**Explanation:**
**Theorem 1.8 (course text):** lim_{x→c} f(x) = L exists **if and only if** both one-sided limits exist **and equal L**:
lim_{x→c⁻} f(x) = lim_{x→c⁺} f(x) = L.

**Example:**
f(x) = x² for x < 1 and f(x) = 2x for x ≥ 1.
- left: lim_{x→1⁻} x² = 1
- right: lim_{x→1⁺} 2x = 2
1 ≠ 2 ⇒ the two-sided limit at 1 **does not exist**, even though f(1) = 2 is perfectly defined.

**Remember:**
Two-sided limit = both sides exist **and match**; one mismatch is enough to destroy it (the function value at the point is irrelevant).

---

# SECTION D — CONTINUITY (Units 031 – 040)

---

## UNIT 031 — Continuity: The Informal Idea

**Explanation:**
f is **continuous at c** if you can draw the graph through (c, f(c)) without lifting your pen — no holes, jumps or vertical asymptotes at that point. Informally: the limit as x → c **equals** the function's value at c.

**Example:**
f(x) = x² is continuous everywhere (smooth parabola). g(x) = 1/x is continuous everywhere except x = 0 (vertical asymptote).

**Remember:**
Continuous at c ⇔ **lim_{x→c} f(x) = f(c)** — three things must cooperate: the limit exists, f(c) exists, and they are **equal**.

---

## UNIT 032 — The ε–δ Definition of Continuity

**Explanation:**
From the course text: f is continuous at c if for every ε > 0 there exists δ > 0 such that
**|f(x) − f(c)| < ε whenever |x − c| < δ, x ∈ D.**
Compare with the limit definition (Unit 016): identical, except **0 < |x − c|** is replaced by **|x − c|** — here x = c is allowed (and trivially satisfies the inequality).

**Example:**
Prove f(x) = 2x + 1 is continuous at x = 1 (f(1) = 3): |f(x) − 3| = |2x − 2| = 2|x − 1|. Given ε, choose δ = ε/2. Then |x − 1| < δ ⇒ |f(x) − 3| < ε. ✓

**Remember:**
Continuity's ε–δ is the **limit's ε–δ with the puncture filled in** — the point itself is now included.

---

## UNIT 033 — The Three-Step Continuity Test

**Explanation:**
To verify continuity at c, check in order:
1. **f(c) is defined** (the point exists).
2. **lim_{x→c} f(x) exists** (both sides agree, Unit 030).
3. **lim_{x→c} f(x) = f(c)** (limit matches the value).

**Example:**
f(x) = (x² − 1)/(x − 1) at x = 1: Step 1 fails — f(1) undefined ⇒ discontinuous (a removable hole).
g(x) = x² for x ≠ 1, g(1) = 5: Steps 1, 2 pass (limit = 1), Step 3 fails (1 ≠ 5) ⇒ removable discontinuity.

**Remember:**
Any of the three steps failing ⇒ **discontinuous**; the exam loves functions that pass two steps and fail the third.

---

## UNIT 034 — Sequential Characterization of Continuity

**Explanation:**
**Theorem 1.9 (course text):** f is continuous at c **iff** for every sequence xₙ → c (with xₙ in D), f(xₙ) → f(c). And when c is an accumulation point, this is equivalent to lim_{x→c} f(x) = f(c).

**Theorem 1.10 (contrapositive):** f is discontinuous at c iff some sequence xₙ → c has f(xₙ) **not** converging to f(c).

**Example:**
f = 1 at x = 0 and 0 elsewhere. Take xₙ = 1/n → 0: f(xₙ) = 0 for all n → 0 ≠ f(0) = 1 ⇒ discontinuous at 0.

**Remember:**
Continuity = **sequences behave**: convergent in ⇒ images converge out (to the right place).

---

## UNIT 035 — Where the Standard Functions Are Continuous

**Explanation:**
From the course examples:
- **Polynomials** p: continuous at **every** real c (p(x) → p(c) always).
- **Rationals** R = p/q: continuous at every c with **q(c) ≠ 0**.
- **sin x and cos x**: continuous **everywhere** (since lim_{x→c} sin x = sin c, lim cos x = cos c).

**Example:**
R(x) = (x + 1)/(x² − 9) is continuous everywhere except x = 3 and x = −3 (where the denominator is zero).

**Remember:**
Polynomials/sine/cosine: **continuous everywhere**; rationals: continuous **except at denominator zeros**.

---

## UNIT 036 — Algebra of Continuous Functions

**Explanation:**
**Theorem 1.11 (course text):** if f and g are continuous at c, then so are:
(i) f ± g, (ii) f·g and k·f (k constant), (iii) f/g **provided g(c) ≠ 0**.

**Example:**
h(x) = (x² + 3)·sin x is continuous everywhere: polynomial ✓, sine ✓, product of continuous functions ✓ (g(c) = sin c is never a problem for products; the quotient rule would need the denominator non-zero).

**Remember:**
Continuity is **preserved by arithmetic** — the only caveat: when dividing, the **denominator's value** must not be zero.

---

## UNIT 037 — Composition of Continuous Functions

**Explanation:**
**Theorem 1.12 (course text):** if f is continuous at c, and g is continuous at **f(c)**, then the composite g∘f is continuous at c. (Course condition: f(D) ⊆ E so the composition is defined.)

**Example:**
f(x) = x² continuous at 2; g(y) = √y continuous at f(2) = 4; therefore g(f(x)) = √(x²) = |x| is continuous at 2. ✓

**Remember:**
Continuous inside + continuous outside (at the right point) ⇒ **continuous composite** — chains of continuous functions stay continuous.

---

## UNIT 038 — Bounded Functions

**Explanation:**
f: D → R is **bounded** if some number M satisfies **|f(x)| ≤ M for all x in D** — the outputs never escape a fixed window [−M, M].

Course examples:
1. sin x and cos x on ℝ: bounded (|sin x| ≤ 1, |cos x| ≤ 1).
2. f(x) = 1/(1 − x) on [0, 1): **not** bounded (as x → 1⁻ the values shoot to +∞).
3. Polynomials of degree ≥ 1 on ℝ: **not** bounded (they run off to ±∞).

**Example:**
f(x) = 5 is bounded with any M ≥ 5; f(x) = x² on [0, 3] is bounded (M = 9), but on ℝ it is not.

**Remember:**
Bounded = outputs trapped inside **one fixed window**; blow-ups and high-degree polynomials on all of ℝ break boundedness.

---

## UNIT 039 — Discontinuities: Types and Detection **[Supplementary]**

**Explanation:**
The course defines discontinuity via sequences (Theorem 1.10); standard exams also ask for the **types** (supplementary — standard taxonomy, consistent with the course but not quoted from it):
1. **Removable:** limit exists, but ≠ f(c) (or f(c) undefined) — a hole you could "plug".
2. **Jump:** left and right limits both exist but differ (Unit 030's example).
3. **Infinite:** function blows up near c (e.g. 1/x at 0).

**Example:**
- Removable: f(x) = sin x / x at x = 0 (limit 1, value undefined).
- Jump: f(x) = |x|/x at 0 (sides −1 and +1).
- Infinite: f(x) = 1/(x − 2) at x = 2.

**Remember:**
Classify by **which step** of the three-step test (Unit 033) fails and whether the limits on the two sides **exist/match**.

---

## UNIT 040 — Module 1 Exam Checklist & Common Mistakes

**Explanation:**
By now you should be able to:
- ✅ State function, domain, range, even/odd, transformations, composition, inverses (Units 001–013).
- ✅ Use the ε–δ definition, limit laws, squeeze theorem, basic & trig limits (Units 014–027).
- ✅ Evaluate one-sided limits and apply Theorem 1.8 (Units 028–030).
- ✅ Apply the three continuity tests, algebra/composition theorems, boundedness (Units 031–038).

**Common exam mistakes to avoid:**
1. Confusing **lim_{x→c} f(x) = L** with **f(c) = L** — different questions entirely.
2. Using the quotient law when the **denominator's limit is 0**.
3. Reading f(x−2) as "shift left" — it shifts **right**.
4. Claiming f(x) = x² has an inverse on all of ℝ (it is **not** one-to-one).
5. Forgetting **radians** in lim sin x / x = 1.

**Remember:**
Module 1 = **functions → limits → one-sided limits → continuity**; every later theorem (MVT, Taylor, partial derivatives) silently assumes these foundations.

---

# DAY 01 SELF-CHECK (informal — not Quiz 01)

Answer from memory, then check against the answer key.

1. What single property separates a function from a general relation?
2. State the range of f(x) = √(9 − x²) on its natural domain.
3. Is f(x) = x⁵ − x odd, even, or neither? Show the test.
4. (g ∘ f)(x) for f(x) = x + 1, g(x) = 1/x — and its domain?
5. When does f⁻¹ exist as a function?
6. Write the ε–δ definition of lim_{x→c} f(x) = L in words.
7. Why is 0/0 not an answer to a limit question?
8. Evaluate lim_{x→0} sin(7x)/(3x).
9. f is continuous at c — state the three-step test.
10. f(x) = 1/(x−1) at x = 1: which type of discontinuity, and why?
11. TRUE or FALSE: if lim_{x→c} f(x) exists, its value must equal f(c).
12. What does the squeeze theorem require of both bounds?
13. Which is bounded on ℝ: sin x or x³?
14. lim_{x→2} (x²−4)/(x−2) = ?
15. Name one reason a two-sided limit can fail to exist.

<details>
<summary><b>Answer key — click to reveal</b></summary>

1. Each input maps to **exactly one** output.
2. Natural domain: −3 ≤ x ≤ 3; output √(9−x²) ∈ [0, 3]; range = **[0, 3]**.
3. Odd: f(−x) = (−x)⁵ − (−x) = −x⁵ + x = −f(x).
4. (g∘f)(x) = 1/(x+1); domain: all real x **except −1**.
5. Exactly when f is **one-to-one** on its domain.
6. Every output tolerance ε > 0 has some input window δ > 0 so that 0 < |x−c| < δ forces |f(x) − L| < ε.
7. It is an **indeterminate form** — factor/simplify first; the true limit may be anything.
8. 7/3 (multiply and divide by 7: (7/3)·[sin7x/(7x)] → (7/3)·1).
9. f(c) defined; lim_{x→c} f(x) exists; the two are **equal**.
10. **Infinite** discontinuity (vertical asymptote at x = 1).
11. **FALSE** — the limit may exist while f(c) differs or is undefined (removable case).
12. Both must converge to the **same** limit L.
13. **sin x** (x³ is unbounded on ℝ).
14. **4** (cancel (x−2): x+2 → 4).
15. Left ≠ right; oscillation; or blow-up to infinity (any one).

</details>

---

*End of Day 01 · Next session: MTH 201 Day 02 — Unit 041 onward (Module 2: Differentiation & Integration Techniques).*
*Sources: course PDF Study Session 1 (pp. 8–16), Week 1 slides, Full Course Summary. Units 039 and parts of 024 are standard supplementary material, clearly marked.*
