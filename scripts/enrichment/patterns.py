# Expanded multiline audit notes for all 26 Differential Calculus patterns (DC-01 to DC-26).

PATTERNS = {
    "DC-01": {
        "spotItFast": r"""- A $0/0$ fraction where leading terms visibly cancel inside a sum or difference (e.g., $\tan x - \sin x$, $e^{ax} - 1 - ax$, $\sin x - x$).
- A finite limit containing unknown parameters $\alpha, \beta$ (requiring lower-order terms to vanish).
- An $\infty - \infty$ difference of square roots as $x \to \infty$.""",
        "notesShortcut": r"""- **Notes Pt 38 (Maclaurin expansion):** Expand each numerator/denominator term **one order past the leading cancellation** rather than repeatedly differentiating with L'Hospital.
- **Notes Pt 5–6 (Equivalents):** Use $\sin x \sim x$, $\tan x \sim x$, $1 - \cos(ax) \sim \frac{a^2 x^2}{2}$, $e^{ax}-1 \sim ax$ **only on whole multiplied/divided factors**.
- **Notes Pt 6, M7 ($\infty - \infty$ roots):** Multiply and divide by the conjugate sum, then divide numerator and denominator by the highest power of $x$.""",
        "primaryTraps": r"""- **Equivalent-in-a-sum trap:** Replacing $\tan x - \sin x$ by $x - x = 0$ is invalid because leading terms cancel. Always keep at least the $x^3$ term.
- **L'Hospital converse trap (Notes Pt 11):** $\lim \frac{f'}{g'} = L \implies \lim \frac{f}{g} = L$, but if $\lim \frac{f'}{g'}$ oscillates (DNE), the original limit can still exist!
- **Leading-coefficient slip at $\infty$:** In $\sqrt{4x^2 + ax} - \sqrt{4x^2 + bx}$, the denominator contributes $\sqrt{4} + \sqrt{4} = 4$, not $2$.""",
    },
    "DC-02": {
        "spotItFast": r"""- The variable $x$ appears in **both** the base and the exponent ($1^\infty$, $0^0$, or $\infty^0$ forms).
- An abstract differentiable function with $\lim_{x\to\infty} f'(x) = L$ sits inside $\left(1 + \frac{f(x)}{x^2}\right)^x$.
- A product mixes a growing factor ($x^k$) with a floor/step factor like $\lfloor c/x \rfloor$ as $x \to \infty$.""",
        "notesShortcut": r"""- **Notes Pt 10 ($1^\infty$ shortcut):** If $f \to 1$ and $g \to \infty$, jump straight to $\lim f^g = \exp\!\bigl(\lim g(f - 1)\bigr)$.
- **Notes Pt 10 ($0^0, \infty^0$ 4-step log method):** Set $y = f^g$, compute $M = \lim g\log f$, and **remember to return $L = e^M$**.
- **Notes Pt 9 (Growth hierarchy):** As $x \to \infty$, $\log x \ll x^a \ll e^{px}$ for every $a > 0, p > 0$; as $x \to 0^+$, $x^a (\log x)^k \to 0$.
- **Notes Pt 7 (Exact $0 \times \infty$):** Check whether a factor becomes **identically $0$** near the limit point — if so, the product is exact $0$.""",
        "primaryTraps": r"""- **Forgetting to exponentiate back:** Returning $M = \lim g\log f$ instead of $e^M$ (especially common in NAT questions).
- **Exact-$0$ vs tending-to-$0$:** Replacing $\lfloor 5/x \rfloor$ with $5/x$ turns an exact $0$ (for all $x > 5$) into a fake $\infty$.
- **Treating $0^0$ as $0$:** $\lim_{x\to 0^+} (\sin x)^x = e^0 = 1$, not $0$.""",
    },
    "DC-03": {
        "spotItFast": r"""- A fixed number of terms $k$ (NOT going to $\infty$) summed and multiplied by $n$: $n\bigl[\sum_{j=1}^k f(a + j/n) - k f(a)\bigr]$.
- An asymmetric difference quotient $n\bigl[f(a + p/n) - f(a - q/n)\bigr]$.
- A $\lim_{h\to 0}$ expression where $h$ shifts the argument asymmetrically (e.g., $\frac{1}{x} + h$ instead of $\frac{1}{x+h}$).
- A $0/0$ fraction containing $\int_{u(x)}^{v(x)} f(t)\,dt$.""",
        "notesShortcut": r"""- **Notes Pt 22 (Derivative definition):** Add and subtract $f(a)$ to convert $n\bigl[f(a+p/n)-f(a-q/n)\bigr] \to (p+q)f'(a)$, and $\sum_{j=1}^k j \cdot \frac{f(a+j/n)-f(a)}{j/n} \to \frac{k(k+1)}{2}f'(a)$.
- **Shifted-argument trick:** Treat $x$ as a constant and literally take $\left.\frac{d}{dh}(\cdots)\right|_{h=0}$.
- **FTC + Leibniz rule:** For $0/0$ integral limits, differentiate using $\frac{d}{dx}\int_{u(x)}^{v(x)} f(t)\,dt = f(v(x))v'(x) - f(u(x))u'(x)$.""",
        "primaryTraps": r"""- **Riemann-sum confusion:** A sum from $j=1$ to a **fixed** integer (like $8$ or $10$) is a derivative sum, NOT an integral $\int_0^1 f(x)\,dx$.
- **Sign/dominance error in lower bound:** In $\int_{x^2}^{x^3} f(t)\,dt$, as $x \to 0$, $x^2 \gg x^3$, so the **lower** bound dominates and contributes a minus sign.
- **Wrong differentiation variable:** Differentiating $x\cos(1/x)$ w.r.t. $x$ instead of $(x+h)\cos(1/x+h)$ w.r.t. $h$ gives the completely wrong derivative.""",
    },
    "DC-04": {
        "spotItFast": r"""- Expressions containing $\lfloor \cdot \rfloor$, $\{\cdot\}$, $|x|/x$, $e^{1/x}$, or $\sin(1/x)$ / $\cos(\pi/x)$ as $x \to 0$ or $x \to n$.
- A piecewise function with an unknown constant $k$ asking when a two-sided limit exists.
- Ratios like $\lfloor \sin x / x \rfloor$ or $\lfloor \tan x / x \rfloor$ near $x = 0$.""",
        "notesShortcut": r"""- **Notes Pt 2 (Piecewise existence):** Compute LHL and RHL separately and equate them; verify any parameter yields real values.
- **Notes Pt 4 (Sandwich with floor):** Substitute $y = 1/x$, start from $y - 1 < \lfloor y \rfloor \le y$, and track sign flips when dividing by $y < 0$.
- **Notes Pt 4 ($1^-$ vs $1^+$):** Use $\sin x < x < \tan x$ on $(0, \pi/2)$ (and evenness) so $\frac{\sin x}{x} \to 1^-$ ($\lfloor\cdot\rfloor = 0$) and $\frac{\tan x}{x} \to 1^+$ ($\lfloor\cdot\rfloor = 1$).
- **Notes Pt 8 (DNE):** Use LHL $\neq$ RHL for jumps ($e^{1/x}$), and two sequences $x_n, y_n \to 0$ for oscillations.""",
        "primaryTraps": r"""- **Plugging in before taking floor:** Writing $\lim_{x\to 0}\lfloor \sin x/x \rfloor = \lfloor 1 \rfloor = 1$ misses that $\sin x/x$ stays strictly below $1$ for $x \neq 0$, so the floor is $0$.
- **Ignoring the $x < 0$ sign flip:** Dividing $7y - 1 < \lfloor 7y \rfloor \le 7y$ by $y < 0$ reverses inequalities; here both sides still squeeze to $7$.
- **Misreading $\frac{\sin x}{x}\cos(\pi/x)$:** $\frac{\sin x}{x} \to 1$ (NOT $0$), so it does **not** kill the oscillation of $\cos(\pi/x)$.""",
    },
    "DC-05": {
        "spotItFast": r"""- Products involving a jumping function ($\lfloor x \rfloor$, $\lfloor x^2 \rfloor$, $\operatorname{sgn}(x)$) and a smooth factor ($\sin \pi x$, $|x|$).
- Compositions $\lfloor \sin \pi x \rfloor$ or $\lfloor \cos \pi x \rfloor$ on a **closed** interval $[-1, 1]$.
- Probability cross-topic questions defining $Y = \min\{X, b\}$ or $Y = \max\{a, \min\{X, b\}\}$ and asking about $F_Y$.""",
        "notesShortcut": r"""- **Notes Pt 16 (Jump cancellation):** A bounded jump discontinuity times a continuous factor that vanishes at the jump point becomes **continuous** (check LHL = RHL = $f(a) = 0$).
- **Notes Pt 13 (Closed endpoints):** At left endpoint $a$ check only RHL = $f(a)$; at right endpoint $b$ check only LHL = $f(b)$.
- **Local extrema inside floor:** If $g(x)$ hits an integer $m$ at a **local minimum**, $g \in [m, m+\epsilon)$ nearby so $\lfloor g \rfloor = m$ (continuous). If it hits $m$ at a **local maximum**, $g \in (m-\epsilon, m)$ nearby so $\lfloor g \rfloor = m-1 \neq m$ (removable jump).
- **Censored CDF:** Jump size at $y = c$ equals the exact point mass $P(Y = c)$.""",
        "primaryTraps": r"""- **Assuming disc. $\times$ conts. = disc.:** $\lfloor x \rfloor \sin(\pi x)$ is continuous on ALL of $\mathbb{R}$, and $\operatorname{sgn}(x)|x| = x$ has no jump at $0$.
- **$|f|$ continuous $\implies f$ continuous:** False! Dirichlet $\pm 1$ has $|f| \equiv 1$ continuous everywhere.
- **Endpoint confusion:** Checking both sides at $x = \pm 1$ for a function defined only on $[-1, 1]$ creates fake discontinuities.""",
    },
    "DC-06": {
        "spotItFast": r"""- Functions split by $x \in \mathbb{Q}$ vs $x \notin \mathbb{Q}$ (Dirichlet-type).
- Oscillatory terms $\sin(1/x^q)$ or $\sin(1/x) - \cos(1/x)$ paired with a damping factor $|x|^p$ or $\sqrt{|x|}$ near $x = 0$.
- Value at $x = 0$ defined indirectly via a sequence limit like $\lim_{n\to\infty} a_n^{1/n} = r < 1$.""",
        "notesShortcut": r"""- **Notes Pt 18 (Matching rule):** If $f(x) = g(x)$ on $\mathbb{Q}$ and $h(x)$ on $\mathbb{Q}^c$ with $g, h$ continuous, then $f$ is continuous **exactly at the real roots of $g(x) = h(x)$**.
- **Notes Pt 4 (Oscillation damping):** Rewrite $\sin(1/x) - \cos(1/x) = \sqrt{2}\sin(1/x - \pi/4)$. Multiplying by $|x|^p$ for **any** $p > 0$ forces continuity at $0$ via Squeeze.
- **Root-test limit cue:** $a_n^{1/n} \to r \in [0, 1)$ implies $a_n \to 0$ (not $r$!).""",
        "primaryTraps": r"""- **Thinking $\mathbb{Q}/\mathbb{Q}^c$ functions can be continuous at most once:** They can be continuous at 0, 1, 2, 3, or infinitely many points — solve $g(x) = h(x)$!
- **Composition surprise:** If $f$ maps $\mathbb{R} \to \{1, -1\} \subset \mathbb{Q}$, then $f \circ f \equiv 1$ is continuous everywhere.
- **Misreading $\lim a_n^{1/n} = 2/3$ as $\lim a_n = 2/3$:** That changes $f(0)$ and ruins the continuity check.""",
    },
    "DC-07": {
        "spotItFast": r"""- Statements involving "Intermediate Value Property (IVP)" without assuming continuity.
- Questions asking whether $f$ is one-one / onto, or whether $f(x) = 0$ has "at least" vs "exactly" $k$ roots.
- Odd-degree polynomials with all positive derivative terms, or parity questions on $f(x)(f(x) \pm f(-x))$.""",
        "notesShortcut": r"""- **Notes Pt 20 (Three IVP golden rules):**
  1. IVP + monotone $\implies$ continuous.
  2. IVP + values in a gappy set ($\mathbb{Z}, \mathbb{Q}, \{0,1\}$) $\implies$ constant.
  3. IVP + injective $\implies$ strictly monotone $\implies$ continuous.
- **Notes Pt 19 (Convex combinations):** If $\alpha_i > 0, \sum \alpha_i = 1$, then $\sum \alpha_i f(x_i)$ lies between $\min f(x_i)$ and $\max f(x_i)$, so IVT guarantees a point attaining it.
- **Notes Pt 21 (EVT):** Continuous on compact $[a, b] \implies$ bounded and attains both global max and min.""",
        "primaryTraps": r"""- **IVP $\not\Rightarrow$ continuous and IVP $\not\Rightarrow$ bounded:** $\frac{1}{x}\sin\frac{1}{x}$ (with $f(0)=0$) satisfies IVP on $[0,1]$ yet is unbounded!
- **"At least" vs "exactly" & range equality:** IVT gives *at least* one zero per sign change; knowing $f(0)=-2, f(1)=3$ only guarantees range **contains** $[-2, 3]$, not equals it.
- **Zero-function parity trap:** The identically zero function $k(x) \equiv 0$ is **both** even and odd.""",
    },
    "DC-08": {
        "spotItFast": r"""- Sums/products with $|x - a|$, $(x - a)|x - a|$, or fractional powers $x|x|^{1/2}$.
- $\mathbb{Q}/\mathbb{Q}^c$ splits asking for parameters making $f$ differentiable at $x = a$.
- Oscillatory powers $x^p \sin(1/x^q)$ or $x\sin^2(1/x)$ vs $x\sin x\sin(1/x)$ at $x = 0$.
- Integrals $G(x) = \int_0^x g(t)\,dt$ of piecewise functions, or abstract "twice differentiable" ($D^2$ vs $C^2$) MSQs.""",
        "notesShortcut": r"""- **Notes Pt 22 (Order of checks):** Always verify **continuity first**, then compare LHD and RHD from first principles.
- **Smoothing factor rule:** $|x-a|$ has a corner at $a$, but multiplying by $(x-a)$ yields $(x-a)|x-a|$, which **is differentiable** at $a$ with derivative $0$.
- **$\mathbb{Q}/\mathbb{Q}^c$ tangency:** Differentiability at $x = a$ requires **both** $g(a) = h(a)$ and $g'(a) = h'(a)$.
- **FTC rule:** $G(x) = \int_0^x g(t)\,dt$ is differentiable at $x = c$ whenever $g$ is **continuous** at $c$ (even if $c$ is a piecewise formula switch!).""",
        "primaryTraps": r"""- **Assuming every $|x-a|$ breaks differentiability:** Check whether a factor $(x-a)$ smooths out the corner before counting non-diff. points.
- **$D^1 \not\Rightarrow C^1$ and $D^2 \not\Rightarrow C^2$:** $x^2\sin(1/x)$ is differentiable at $0$ with discontinuous $f'$; similarly a twice-differentiable $h$ has continuous $h'$ (bounded on $[a,b]$), **not** necessarily continuous $h''$.
- **Thinking $\sin^2(1/x)$ converges:** Squaring makes it non-negative ($[0,1]$), not convergent — it still oscillates!""",
    },
    "DC-09": {
        "spotItFast": r"""- Questions asking for the **exact** or **minimum** number of real roots of a polynomial, transcendental equation ($x + a\pi\cos x = 0$), or derivative $h^{(k)}$.
- Equations matching the integrating-factor pattern $p'(x) + k\,p(x) = 0$.
- Product functions $h(x) = x(x-b)g(x)$ combined with root count of $g$ on $(0, b)$.
- Parameter bounds for an even-degree polynomial ($x^4 + bx^3 + c = 0$) to have **no** real root.""",
        "notesShortcut": r"""- **Notes Pt 24 (Iterated Rolle):** $n$ distinct zeros of $f \implies$ at least $n - k$ distinct zeros of $f^{(k)}$ (provided $f^{(k)}$ exists). In reverse, $m$ zeros of $f' \implies$ at most $m + 1$ zeros of $f$.
- **Integrating factor trick:** Rewrite $p'(x) + kp(x) = 0$ as $(e^{kx}p(x))' = 0$ and apply Rolle between zeros of $p$ (plus end behavior as $x \to \pm\infty$ to exhaust degree!).
- **Transcendental root counting:** Locate all local extrema where $f'(x) = 0$, compute the sign of $f$ at every extremum and key boundary point, and count sign changes.""",
        "primaryTraps": r"""- **Dropping endpoint roots:** In $h(x) = x(x-3)g(x)$, the factor $x(x-3)$ supplies **2 extra roots** ($0$ and $3$) on top of $g$'s roots in $(0,3)$.
- **Missing dips near boundary roots:** On $x + 2\pi\cos x = 0$, $x = -2\pi$ is an exact root with $f'(-2\pi) = 1 > 0$, forcing the curve up and back down for another root nearby!
- **Saying Rolle proves "exactly one":** Rolle guarantees *at least* one root; you need degree bounds or monotonicity to prove *exact* count.""",
    },
    "DC-10": {
        "spotItFast": r"""- Values of $f$ given at 3–4 points asking about $f'(c)$ and $f''(c) = 0$.
- An equation of the form $f'(c) = \frac{K}{g'(f(c))}$ suggesting an auxiliary function $h(x) = g(f(x))$.
- Asymptotic questions: $f \in C^1(0,\infty)$ with $\lim_{x\to\infty} f(x) = L$, asking about $\lim f'$, $\limsup f'$, $\liminf f'$, or $\liminf |f'|$.""",
        "notesShortcut": r"""- **Notes Pt 26 (Slope-matching + Rolle):** Compute average slopes $\frac{f(b)-f(a)}{b-a}$ on disjoint subintervals. If two match, LMVT gives $f'(c_1) = f'(c_2)$, and Rolle on $f'$ gives $f''(c_3) = 0$.
- **Asymptotic LMVT on $[n, n+1]$:** Gives $c_n \in (n, n+1)$ with $f'(c_n) = f(n+1) - f(n) \to 0$, forcing $\liminf_{x\to\infty}|f'(x)| = 0$.
- **Auxiliary-function pattern:** Spot the chain-rule derivative inside $f'(c)g'(f(c)) = K$ and apply LMVT to $h(x) = g(f(x))$.""",
        "primaryTraps": r"""- **High-frequency oscillation counterexample:** $f(x) = 4 + \frac{\sin(x^3)}{x+2} > 0$ tends to $4$, yet $\limsup f' = +\infty$ and $\liminf f' = -\infty$ — only $\liminf |f'| = 0$ holds!
- **Quadratic-midpoint habit:** $c = \frac{a+b}{2}$ works for quadratics (Notes Pt 25), **not** for cubics or general functions.
- **Strictly increasing $\not\Rightarrow f' > 0$:** $f(x) = x^3$ is strictly increasing on $\mathbb{R}$ even though $f'(0) = 0$.""",
    },
    "DC-11": {
        "spotItFast": r"""- Global Hölder/Lipschitz bounds like $|f(x) - f(y)| \le C |g(x - y)|^\alpha$.
- Two-sided difference bounds like $A(x-y) \le f(x)-f(y) \le A(x-y) + B(x-y)^2$.
- Differentiable function with $|f'(x)| \le M$ and pinned values $f(a), f(b)$ ("tent" bound or linearity saturation).
- Sign condition on $f(x)f'(x)$ ($> 0$ or $< 0$).""",
        "notesShortcut": r"""- **Notes Pt 28 (Effective-power rule):** As $t = x-y \to 0$, write $|g(t)|^\alpha \sim c|t|^p$. Whenever the **effective power $p > 1$**, $f' \equiv 0$ so $f$ is constant.
- **Two-sided squeeze:** Divide by $(x-y)$ (flipping inequalities when $x < y$), let $x \to y^{\pm}$ to pin $f'(y) = A$ everywhere, then integrate to $f(x) = Ax + C$.
- **$f(x)f'(x)$ identity:** Notice $\frac{d}{dx}[(f(x))^2] = 2f(x)f'(x)$ directly controls monotonicity of $|f|$.""",
        "primaryTraps": r"""- **Answering $\alpha > 1$ by habit:** For $|1 - \cos t|^\alpha \sim |t|^{2\alpha}$, $p = 2\alpha > 1 \implies \alpha > \frac{1}{2}$. For $|t|^{\alpha/2}$, $p = \frac{\alpha}{2} > 1 \implies \alpha > 2$.
- **Assuming $f > 0$ in $f(x)f'(x) > 0$:** $f(x) = -e^x$ satisfies $ff' > 0$ yet is negative and strictly **decreasing** — only $|f|$ is guaranteed increasing!
- **Tent-apex differentiability trap:** A sharp corner at the midpoint violates differentiability, turning $\int f \le \text{Area}$ into strict $<$.""",
    },
    "DC-12": {
        "spotItFast": r"""- Two functions $f, g$ on $[a, b]$ asking for $c$ with $\frac{f(b)-f(a)}{g(b)-g(a)} = \frac{f'(c)}{g'(c)}$.
- "Can this function $g$ be the derivative $f'$ of some differentiable function?"
- Everywhere-differentiable $f$ with $f'(x) \neq 0$ (NO $C^1$ assumption!).""",
        "notesShortcut": r"""- **Notes Pt 30 (Cauchy's MVT):** Check all 3 hypotheses — continuous on $[a,b]$, differentiable on $(a,b)$, **and $g'(x) \neq 0$ on $(a,b)$** (which automatically ensures $g(b) \neq g(a)$).
- **Notes Pt 31 (Darboux's theorem):** Every derivative satisfies the IVP without needing continuity. Therefore, any function with a **jump** or **removable** discontinuity cannot be a derivative.
- **Darboux + $f' \neq 0$:** Prevents sign change, forcing $f' > 0$ everywhere or $f' < 0$ everywhere $\implies f$ strictly monotone.""",
        "primaryTraps": r"""- **Forgetting $g'(x) \neq 0$ on $(a,b)$:** On $[-1,1]$, $g(x) = x^2$ has $g'(0) = 0$ and $g(1) = g(-1)$, so the quotient form of Cauchy's MVT fails.
- **Assuming $f'$ continuous is required for IVP:** Darboux works even when $f'$ has an oscillatory discontinuity like $2x\sin(1/x) - \cos(1/x)$.
- **Applying LMVT separately to $f$ and $g$:** Yields two different points $c_1 \neq c_2$, not a shared $c$.""",
    },
    "DC-13": {
        "spotItFast": r"""- Explicit high-order derivative $y^{(n)}(x)$ or $y^{(n)}(a)$ (e.g., $n = 10$) of a product like $P(x)e^{ax}$ or $x\cos(bx)$.
- Rational function $\frac{1}{x^2 + bx + c}$ or $\log\frac{1+x}{1-x}$ asking for $y^{(n)}$.
- *Syllabus Gap ★ (0 PYQs in 2005–2025 PDF; explicitly listed in JAM 2027 MS syllabus).*""",
        "notesShortcut": r"""- **Notes Pt 33 (Leibniz rule):** Choose $u$ = the **polynomial factor** (dies after $\deg u$ derivatives) and $v$ = the factor with a known $n$-th derivative.
- **Notes Pt 32 (Standard $n$-th derivatives):**
  - $(ax+b)^{-1}$: $(-1)^n n! a^n (ax+b)^{-(n+1)}$
  - $\log(ax+b)$: $(-1)^{n-1}(n-1)! a^n (ax+b)^{-n}$
  - $\cos(ax+b)$: $a^n \cos(ax + b + n\pi/2)$
- **Partial fractions first:** Decompose quadratics before applying $(ax+b)^{-1}$ rule.""",
        "primaryTraps": r"""- **Swapping $u$ and $v$:** Picking $u = e^{2x}$ creates an infinite-looking sum instead of a 2–3 term sum.
- **Mixing up $n!$ and $(n-1)!$:** Reciprocal uses $(-1)^n n!$ with power $n+1$; logarithm uses $(-1)^{n-1}(n-1)!$ with power $n$.
- **Missing binomial coefficient or phase shift:** In $(x\cos 2x)^{(10)}$, the second term carries $\binom{10}{1} = 10$, and $\cos(2x + n\pi/2)$ controls the sign.""",
    },
    "DC-14": {
        "spotItFast": r"""- Asking for the coefficient of $x^n$ or $f^{(k)}(0)$ for a moderately large $k$ (e.g., $f^{(6)}(0)$).
- An implicit relation $f'(x) = p(x, f(x))$ with initial value $f(0)$ asking for a Taylor coefficient.
- Explicit mention of Lagrange remainder $R_n$, Cauchy remainder, error bound, or convergence of Maclaurin series at endpoints $x = \pm 1$.
- *Syllabus Gap ★ (Remainders had 0 direct PYQs in 2005–2025 PDF).*""",
        "notesShortcut": r"""- **Notes Pt 36 (Read from series):** Expand using Notes Pt 38 standard series and use $f^{(n)}(0) = n! \times [x^n]$ — **never differentiate 6 times by hand!**
- **ODE-style recursion:** Plug $x=0$ into $f'(x)$ to get $f'(0)$, differentiate once to get $f''(0)$, and divide by $2!$ for the $x^2$ coefficient.
- **Notes Pt 35 (Remainders):** Equate Lagrange $\frac{f^{(n+1)}(c_L)}{(n+1)!}(x-a)^{n+1}$ and Cauchy $\frac{f^{(n+1)}(c_C)}{n!}(x-c_C)^n(x-a)$ directly when they represent the same $R_n(x)$.""",
        "primaryTraps": r"""- **Forgetting $n!$:** Reporting $f''(0)$ instead of $f''(0)/2!$ for the coefficient of $x^2$, or forgetting to multiply by $6!$ for $f^{(6)}(0)$.
- **Assuming every smooth function equals its Maclaurin series:** $e^{-1/x^2}$ (with $f(0)=0$) has $f^{(n)}(0) = 0$ for all $n$, yet $f(x) \neq 0$ for $x \neq 0$.
- **Wrong convergence domain:** $\tan^{-1} x$ Maclaurin series converges only for $|x| \le 1$, **not** all of $\mathbb{R}$.""",
    },
    "DC-15": {
        "spotItFast": r"""- Low derivatives all vanish at $c$ ($f'(c) = f''(c) = \dots = f^{(n-1)}(c) = 0$) and the first nonzero derivative $f^{(n)}(c)$ is given.
- An extremum attained at an **endpoint** of $[a, b]$ asking for the sign of $f'(a)$ or $f'(b)$.
- Oscillatory min candidates like $x^4(c + \cos(1/x))$ asking whether $f$ is monotone near $0$.""",
        "notesShortcut": r"""- **Notes Pt 42 (Higher-order derivative test):** Look at the **parity** of the first nonzero derivative order $n \ge 2$:
  - $n$ even, $f^{(n)}(c) > 0 \implies$ local min.
  - $n$ even, $f^{(n)}(c) < 0 \implies$ local max.
  - $n$ odd $\implies$ **neither** (point of inflection).
- **Endpoint Fermat rule:** Left-endpoint max $\implies f'(a) \le 0$ (not $=0$!); left-endpoint min $\implies f'(a) \ge 0$.
- **Parameter recovery:** Solve $f'(x_0) = 0$ and $f(x_0) = v_0$ simultaneously, then verify the sign of $f''(x_0)$.""",
        "primaryTraps": r"""- **Ignoring parity of $n$:** Seeing $f^{(5)}(2) = -12 < 0$ and calling it a local max — odd order always changes sign!
- **Forcing $f'(a) = 0$ at a boundary:** Fermat's theorem ($f' = 0$) applies only to **interior** extrema.
- **Strict global min $\not\Rightarrow$ monotone near min:** $x^4(3 + \cos(1/x))$ has a strict global min at $0$, yet $f'(x)$ turns negative infinitely often as $x \to 0^+$.""",
    },
    "DC-16": {
        "spotItFast": r"""- Continuous function on a closed interval $[a, b]$ containing a fractional-power cusp like $(x - c)^{2/3}$.
- Rational function like $\frac{x^2}{x^4 + k}$ on $\mathbb{R}$, or $x^7 + e^{-2x} + 4x$ on $[a, b]$.
- Quadratic + bounded trig terms like $5x^2 + 2\cos x - \sin(2x)$ on $\mathbb{R}$.""",
        "notesShortcut": r"""- **Notes Pt 43 (Closed-interval checklist):** Compare $f$ at **all** interior critical points (both $f'=0$ **and** $f'$ DNE cusps) **plus both endpoints $a$ and $b$**.
- **Strict monotonicity shortcut:** If $f'(x) > 0$ everywhere on $[a, b]$, global min is immediately $f(a)$ and max is $f(b)$ — never try to solve $f'(x) = 0$.
- **AM-GM shortcut:** $\frac{x^2}{x^4 + c} = \frac{1}{x^2 + c/x^2} \le \frac{1}{2\sqrt{c}}$ in 5 seconds.
- **Strict convexity + coercivity:** If $f''(x) \ge m > 0$ everywhere and $f'(x) \to \pm\infty$, $f$ has a unique global (and local) minimum.""",
        "primaryTraps": r"""- **Forgetting endpoints:** On $3(x-1)^{2/3}-(x-1)$ over $[-7, 28]$, the global max is at the left endpoint $x = -7$, not at either interior CP.
- **Reporting the maximizer $x^*$ instead of the max value $f(x^*)$:** Always re-read whether the prompt asks for "the point" or "the value".
- **Sign error on $(-8)^{2/3}$:** $(-8)^{2/3} = ((-8)^{1/3})^2 = (-2)^2 = +4$, always positive.""",
    },
    "DC-17": {
        "spotItFast": r"""- Explicit polynomial or factored $f''(x)$ asking for the number of points of inflection.
- Functions with vertical tangents ($x^{1/3}$), corners in $f'$ ($x|x|$), vertical asymptotes ($1/x$), or flat even powers ($(x-2)^4$).
- Parameter range ensuring $f''(x) > 0$ on all of $\mathbb{R}$.
- *Syllabus Gap ★ (no direct inflection-count PYQ in 2005–2025 PDF).*""",
        "notesShortcut": r"""- **Notes Pt 44 (Sign-change test):** Candidates are where $f''(c) = 0$ **or** $f''(c)$ DNE (with $c$ in the domain and $f$ continuous at $c$). Confirm **sign change** of $f''$ across $c$.
- **Multiplicity shortcut:** For factored polynomial $f''(x)$, **odd** multiplicity roots give inflection points; **even** multiplicity roots do not.
- **Quadratic $f'' > 0$ everywhere:** Positive leading coefficient + discriminant $\Delta < 0$ (strict inequality).""",
        "primaryTraps": r"""- **$f''(c) = 0$ alone is NOT sufficient:** $f(x) = x^4$ has $f''(0) = 0$, yet $f''(x) = 12x^2 \ge 0$ does not change sign (local min, not inflection).
- **Vertical asymptote trap:** $1/x$ changes concavity at $x = 0$, but $0$ is **not** in the domain, so it is not a point of inflection.
- **Open vs closed interval:** $f'' > 0$ everywhere requires $\Delta < 0$ (open interval $(-4, 4)$), excluding the boundary where $f''$ touches $0$.""",
    },
    "DC-18": {
        "spotItFast": r"""- Two-variable rational limit $\lim_{(x,y)\to(0,0)} \frac{x^a y^b}{x^c + y^d}$ (especially when $c \neq d$ or denominator vanishes along $x + y = 0$).
- Asking for the infimum/threshold of a power $p$ so a 2D limit exists.
- Checking whether a homogeneous-style function is **bounded** on all of $\mathbb{R}^2$.""",
        "notesShortcut": r"""- **Notes Pt 48 (Polar test for existence):** Substitute $x = r\cos\theta, y = r\sin\theta$ to get $r^n K(\theta)$. With $K$ bounded and non-constant: $n > 0 \implies$ limit is $0$; $n \le 0 \implies$ DNE.
- **Notes Pt 47 (Curved paths to disprove):** Choose $y^d = m x^c$ to balance denominator terms, or $y = -x + kx^2$ to approach a zero-denominator line $x + y = 0$.
- **Notes Pt 50 (Boundedness):** Try polar ($r \to \infty$), $y = x$, approaching denominator zeros, or AM-GM ($x^6 + y^2 \ge 2|x^3 y|$).""",
        "primaryTraps": r"""- **Linear-path illusion:** Getting $0$ along every straight line $y = mx$ **never** proves a 2D limit exists (e.g., $\frac{x^3 y^2}{x^6+y^4}$ fails along $y^2 = mx^3$).
- **Iterated $\neq$ simultaneous:** Equal iterated limits do not guarantee a 2D limit exists, and unequal iterated limits guarantee it DNE.
- **Boundary power $p$:** For $\frac{|x|^3|y|^p}{x^6+y^6}$, the limit exists strictly for $p > 3$ (not $p = 3$!).""",
    },
    "DC-19": {
        "spotItFast": r"""- Non-smooth slices like $|xy| + ax + by$ asking where $f_x$ exists.
- Radial oscillatory functions $\sqrt{x^2 + y^2}\cos(1/\sqrt{x^2 + y^2})$ at $(0, 0)$.
- Piecewise 2D rationals asking for $f_x(0,0), f_y(0,0)$ or whether discontinuity prevents partials from existing.""",
        "notesShortcut": r"""- **Notes Pt 51 (First principles at $(0,0)$):** Always compute $f_x(0,0) = \lim_{h\to 0}\frac{f(h,0)-f(0,0)}{h}$ and $f_y(0,0) = \lim_{k\to 0}\frac{f(0,k)-f(0,0)}{k}$.
- **Slice trick for $|xy|$:** Fix the other variable **before** differentiating! At $(0,0)$ with $y=0$, $|x\cdot 0| = 0$ is smooth; at $(0,2)$ with $y=2$, $2|x|$ has a corner.
- **Rules away from $(0,0)$:** Use quotient/product rules where a single formula holds on a whole disk around $(x,y)$.""",
        "primaryTraps": r"""- **Assuming continuity is needed for partials:** $\frac{2xy}{x^2+y^2}$ is discontinuous at $(0,0)$, yet $f_x(0,0) = f_y(0,0) = 0$ both exist!
- **Writing $\sqrt{h^2} = h$:** In $r\cos(1/r)$ along $y = 0$, $\frac{\sqrt{h^2}}{h} = \frac{|h|}{h} = \operatorname{sgn}(h)$, which flips sign and oscillates (partials DNE).
- **Quotient rule at $(0,0)$:** Never plug $(0,0)$ into the formula computed for $(x,y) \neq (0,0)$.""",
    },
    "DC-20": {
        "spotItFast": r"""- Homogeneous degree-1 rational $\frac{xy(x-y)}{x^2+y^2}$ or $\frac{x^3}{x^2+y^2}$ asking about continuity, boundedness of partials, and differentiability at $(0,0)$.
- "Which statement is **FALSE** / **NOT true**?" testing the converse of $C^1 \implies$ differentiable.
- Parameter threshold $p$ for $\frac{|x|^p y}{x^2+y^2}$ to be differentiable at $(0,0)$.""",
        "notesShortcut": r"""- **Notes Pt 53 (Definition test):** Compute $f_x(0,0), f_y(0,0)$ first, then check $\lim_{(h,k)\to(0,0)} \frac{f(h,k) - f(0,0) - h f_x(0,0) - k f_y(0,0)}{\sqrt{h^2+k^2}} = 0$ in polar.
- **Degree rule at $(0,0)$:** For homogeneous ratio $\frac{P}{Q}$ (non-vanishing $Q$ away from $0$), continuity needs $\deg P - \deg Q > 0$, while differentiability needs $\deg P - \deg Q > 1$.
- **Exact implication map:** $C^1 \implies \text{diff.} \implies (\text{conts. and } f_x, f_y \text{ exist})$. All reverse arrows are **FALSE**!""",
        "primaryTraps": r"""- **Continuity + partials exist $\not\Rightarrow$ differentiable:** Degree-1 homogeneous rationals are the standard counterexample.
- **Discontinuous partials $\not\Rightarrow$ not differentiable:** $y^2\sin(1/y) + x^2\cos x$ (with $0$ on $y=0$) has discontinuous $f_y$ yet **is** differentiable at $(0,0)$.
- **Bounded partials $\not\Rightarrow$ continuous partials or differentiability:** $\frac{x^3}{x^2+y^2}$ has globally bounded $f_x, f_y$, yet fails both.""",
    },
    "DC-21": {
        "spotItFast": r"""- Piecewise rational $\frac{xy(ax^2 - by^2)}{x^2 + y^2}$ or $x^2\tan^{-1}(y/x) - y^2\tan^{-1}(x/y)$ asking for $f_{xy}(0,0)$ and $f_{yx}(0,0)$.
- MSQs asking when Clairaut / Schwarz's theorem ($f_{xy} = f_{yx}$) applies.
- *Syllabus Gap ★ (0 PYQs in 2005–2025 PDF; covered in Notes Pt 52).*""",
        "notesShortcut": r"""- **Notes Pt 52 (Explicit limit definitions):**
  - $f_{xy}(0,0) = \frac{\partial}{\partial x}\!\left(\frac{\partial f}{\partial y}\right)\Big|_{(0,0)} = \lim_{h\to 0} \frac{f_y(h,0) - f_y(0,0)}{h}$.
  - $f_{yx}(0,0) = \frac{\partial}{\partial y}\!\left(\frac{\partial f}{\partial x}\right)\Big|_{(0,0)} = \lim_{k\to 0} \frac{f_x(0,k) - f_x(0,0)}{k}$.
- **Quick check for $\frac{xy(ax^2+by^2)}{x^2+y^2}$:** $f_y(x,0) = ax \implies f_{xy}(0,0) = a$; $f_x(0,y) = by \implies f_{yx}(0,0) = b$. They agree iff $a = b$.""",
        "primaryTraps": r"""- **Blindly assuming $f_{xy} = f_{yx}$:** Equality requires **continuity** of the mixed partials in a neighborhood (Schwarz/Clairaut), not merely existence at $(0,0)$ or degree-2 homogeneity.
- **Swapping differentiation order:** Using the wrong order flips the sign of $f_{xy}(0,0) - f_{yx}(0,0)$ (e.g., $-5$ instead of $5$).
- **Differentiating before setting the other variable to $0$:** Always simplify the slice $f_y(x, 0) = \lim_{k\to 0} f(x,k)/k$ for fixed $x \neq 0$ first.""",
    },
    "DC-22": {
        "spotItFast": r"""- Expressions asking directly for $xf_x + yf_y$ or $x^2 u_{xx} + 2xy u_{xy} + y^2 u_{yy}$ (especially with $u = \sin^{-1}(\cdot)$ or $\log(\cdot)$).
- Double integrals with variable functions of $x$ in **both** upper limits: $h(x) = \int_0^{v(x)}\int_0^{u(x)} f(s,t)\,ds\,dt$.
- Implicit curve $F(x,y) = 0$ asking for linear approximation $y(x_0 + \Delta x)$.
- *Syllabus Gap ★ (0 direct Euler PYQs in 2005–2025 PDF).*""",
        "notesShortcut": r"""- **Notes Pt 55 (Euler's theorem):** If $f$ is homogeneous of degree $n$:
  - $xf_x + yf_y = nf$
  - $x^2 f_{xx} + 2xy f_{xy} + y^2 f_{yy} = n(n-1)f$.
- **Composite Euler:** For $u = g^{-1}(f)$, apply Euler to $f = g(u)$ and use $f_x = g'(u)u_x \implies xu_x + yu_y = \frac{n g(u)}{g'(u)}$.
- **Notes Pt 54 (2D integral chain rule):** Define $H(a,b) = \int_0^b\int_0^a f$, then $h'(x) = H_a u'(x) + H_b v'(x)$.
- **Implicit diff.:** $\frac{dy}{dx} = -\frac{F_x}{F_y}$ ($F_y \neq 0$), then $y(x_0 + dx) \approx y_0 + y'(x_0)\,dx$.""",
        "primaryTraps": r"""- **Applying Euler directly to $u = \sin^{-1}(f)$:** $u$ itself is not homogeneous — apply Euler to $\sin u = f$ instead!
- **Forgetting $n(n-1)$ vs $n^2$:** Second-order Euler uses $n(n-1)u$, not $n^2 u$.
- **Missing chain factor or minus sign:** Dropping $v'(x) = 2x$ in $\int_0^{x^2}$ or dropping the minus sign in $-F_x/F_y$.""",
    },
    "DC-23": {
        "spotItFast": r"""- Smooth 2D polynomials asking to classify specific points $(a,b)$ as local max, local min, saddle, or "NOT a critical point".
- Separable polynomials $f(x,y) = g(x) - g(y)$ asking for total CP count and classification.
- Non-separable cubics like $x^2(a - y) - y^3 + cy^2 + dy$ where $f_x$ factors nicely.""",
        "notesShortcut": r"""- **Notes Pt 56–57 (Mandatory Step 0):** Plug any candidate point $(a,b)$ into **both $f_x$ and $f_y$ first**. Only if both are $0$ do you compute $r = f_{xx}, s = f_{xy}, t = f_{yy}$ and $D = rt - s^2$.
- **Separable shortcut:** For $g(x) - g(y)$, CPs are the Cartesian product of roots of $g'$, $s = 0$, $r = g''(x)$, and $t = -g''(y)$ — classify in seconds!
- **Factored $f_x = 0$:** Always explore **both** branches (e.g., $x = 0$ **and** $y = 3$).""",
        "primaryTraps": r"""- **Classifying a non-critical point:** Computing $rt - s^2 > 0$ at a point where $\nabla f \neq (0,0)$ produces a completely bogus classification.
- **Dropping a branch of $f_x = 0$:** In $2x(3-y) = 0$, forgetting $y = 3$ misses the saddle points $(\pm 2, 3)$.
- **Dropping $-s^2$ or sign of $t$:** When $r = 0$ and $s \neq 0$, $rt - s^2 = -s^2 < 0$ is immediately a **saddle point**.""",
    },
    "DC-24": {
        "spotItFast": r"""- Critical point at $(0,0)$ where $rt - s^2 = 0$ (Hessian test inconclusive).
- Peano-style surfaces: $(y - ax^2)(y - bx^2)$ or $x^2 - kxy^2$.
- Quadratic plus cubic perturbation: $c(x - y)^2 + d(x^3 + y^3)$ or monkey saddle $x^3 - 3xy^2$.
- Singular quadratic forms like $x^2 + 4xy + 4y^2 - 6x - 12y + 14$ with a whole line of critical points.""",
        "notesShortcut": r"""- **Notes Pt 58 (Direct sign analysis):** Examine $\Delta f = f(x,y) - f(a,b)$ near $(a,b)$: always $\ge 0 \implies$ local min; always $\le 0 \implies$ local max; both signs $\implies$ **saddle**.
- **Null-direction / parabola attack:** If $rt-s^2=0$, move along the line where the quadratic part vanishes ($y = x$ in $2(x-y)^2 + x^3 + y^3$) or along a parabola $y = mx^2$ between the factors of $(y-ax^2)(y-bx^2)$.
- **Line of CPs:** Complete the square directly: $(x + 2y - 3)^2 + 5 \ge 5$.""",
        "primaryTraps": r"""- **The Peano-surface trap:** Testing only straight lines $y = mx$ through $(0,0)$ falsely shows a strict local min on $(y-x^2)(y-4x^2)$ — test the parabola $y = 2x^2$!
- **Misreading $rt - s^2 = 0$:** Inconclusive does **not** mean "neither max, min, nor saddle".
- **Quartic sign trap:** $x^4 + y^4 + kx^2y^2$ is positive definite only for $k > -2$ (for $k = -6$, along $y = x$ it equals $-4x^4 < 0$!).""",
    },
    "DC-25": {
        "spotItFast": r"""- Optimizing a smooth function over a **closed triangle**, **closed disc** $x^2+y^2 \le R^2$, or **closed half-plane** $x + y \ge c$.
- Convex objective whose unconstrained minimum $(x_0, y_0)$ lies just **outside** the feasible region.""",
        "notesShortcut": r"""- **Notes Pt 60 (3-step closed-region checklist):**
  1. Find interior CPs ($f_x = f_y = 0$) and **keep only those inside** the region.
  2. Restrict $f$ to **each boundary edge/curve** as a 1-variable function and find its CPs inside that edge.
  3. Evaluate at **all corner points**, then compare all candidate values.
- **Outside unconstrained min:** For strictly convex $f$, the constrained minimum is forced onto the **boundary**.""",
        "primaryTraps": r"""- **Answering with an infeasible unconstrained min:** Always test whether $(x_0, y_0)$ satisfies **every** defining inequality!
- **Missing corner points or double boundary points:** On a disc $x^2+y^2 = 4$, $x = -1$ produces **two** boundary points $(-1, \pm\sqrt{3})$.
- **Forgetting to check endpoints of a substituted edge variable:** e.g., $x \in [-2, 2]$ on the circle or $x \in [0, 4]$ on the triangle edge.""",
    },
    "DC-26": {
        "spotItFast": r"""- Optimizing a quadratic form $ax^2 + bxy + cy^2$ on the unit circle $x^2 + y^2 = 1$.
- Optimizing on a circle $x^2 + y^2 = R^2$ or hyperbola $x^2 - y^2 = 1$ where substitution leaves a **restricted domain**.
- 3-variable quadratic subject to a linear plane constraint $ax + by + cz = d$.
- Closest / farthest point on a circle $x^2 + y^2 = R^2$ to a fixed point $(x_0, y_0)$.""",
        "notesShortcut": r"""- **Eigenvalue / polar shortcut (circle quadratic form):** For $ax^2+bxy+cy^2$ on $x^2+y^2=1$, max & min are the eigenvalues of $\begin{pmatrix} a & b/2 \\ b/2 & c \end{pmatrix}$ (or use double-angle $\cos 2\theta, \sin 2\theta$).
- **Notes Pt 59 (Substitution + domain):** Replacing $x^2 = R^2 - y^2$ forces $|y| \le R$; replacing $y^2 = x^2 - 1$ forces $|x| \ge 1$. Always compare valid CPs + endpoints!
- **Notes Pt 61 (Lagrange multipliers):** Solve $\nabla f = \lambda \nabla g$ and $g = c$ by expressing $x, y, z$ in terms of $\lambda$ first.
- **Closest point on circle centered at $(0,0)$:** Lies on the **positive** ray $\frac{R}{\|P\|} P$ (antipodal ray gives the maximum distance!).""",
        "primaryTraps": r"""- **Forgetting to halve the $xy$ coefficient:** Using $b$ instead of $b/2$ in the symmetric matrix ruins the eigenvalues.
- **Ignoring domain restriction after substitution:** On $x^2 - y^2 = 1$, the unconstrained vertex $x = \frac{1}{3}$ is **infeasible** ($|x| \ge 1$). On a circle, missing $y = \pm R$ misses endpoint extrema!
- **Thinking $\lambda = 0$ is impossible:** If the constrained min happens to have $\nabla f = (0,0)$ (like $(1,0)$ on $x^2-y^2=1$), $\lambda = 0$ is valid.
- **Antipodal sign flip:** Picking the farthest point $(-a, -b)$ instead of the closest point $(a, b)$.""",
    },
}
