# Expanded multiline solutions for Q59–Q83 (Module E + DC-18 to DC-20).

PROBLEMS = {
    59: {
        "fast": r"""1. Apply the higher-order derivative test (Notes Pt 42): first nonzero derivative is $f^{(5)}(2) = -12$.
2. Because $n = 5$ is **odd**, $f(x) - f(2) \approx \frac{-12}{5!}(x - 2)^5$ **changes sign** across $x = 2$.
3. Therefore $x = 2$ is **neither** a local max nor a local min (point of inflection) — Option **C**.""",
        "standard": r"""1. Since $f'(2) = f''(2) = f'''(2) = f^{(4)}(2) = 0$ and $f^{(5)}(2) = -12 \neq 0$, write Taylor's theorem about $x = 2$ with Lagrange remainder:
   $$f(x) - f(2) = \frac{f^{(5)}(c)}{5!}(x - 2)^5$$
   for some $c$ strictly between $2$ and $x$.
2. Because $f^{(5)}$ exists at $2$ — or by the definition of $f^{(5)}(2)$ as $\lim_{x\to 2}\frac{f^{(4)}(x)}{x-2}$ (iterate monotonicity/LMVT if $f^{(5)}$ is not assumed continuous) — $f^{(5)}(2) = -12 < 0$ implies $f^{(4)}(x) > 0$ for $x < 2$ and $f^{(4)}(x) < 0$ for $x > 2$.
3. Working back up via signs: $f'''(x) < 0$ on both sides (so $f'''$ is decreasing through $0$? Wait: since $f^{(4)} > 0$ left and $< 0$ right, $f'''$ has a local max of $0$ at $2$, so $f''' < 0$ on both sides!).
4. Therefore $f''$ is strictly decreasing through $0$ ($+$ left, $-$ right), so $f'$ has a local max of $0$ at $2$ ($f' < 0$ on both sides!).
5. Thus $f$ is strictly decreasing through $x = 2$: $f(x) > f(2)$ for $x < 2$ and $f(x) < f(2)$ for $x > 2$ — **neither** local max nor local min (**C**).""",
        "alt": [
            r"**Test prototype $f(x) = -(x - 2)^5$:** Matches $f'(2)=\dots=f^{(4)}(2)=0$ and $f^{(5)}(2) = -120 < 0$; clearly decreases straight through $(2, 0)$.""",
        ],
        "mistake": r"""- **What goes wrong:** Seeing the negative sign in $f^{(5)}(2) = -12 < 0$ and instinctively picking "local maximum" (Option **A**).
- **How to avoid it:** Check **even vs odd order first**, and check the **sign** only if $n$ is even!""",
    },
    60: {
        "fast": r"""- **(A) True:** $x = 1$ is an **interior** global max on $(0, 2)$, so Fermat's theorem gives $f'(1) = 0$.
- **(B) False & (C) True:** $x = 0$ is a **left-endpoint** max, so only the right-hand derivative sign $f'(0) \le 0$ is forced (NOT $= 0$!).
- **(D) False:** $f(2)$ is not given to be a local extremum (counterexample: $f(x) = -x^2(x-1)^2$ has $f'(2) = -12 < 0$).
- Answer: **A, C**.""",
        "standard": r"""1. **(A):** Since $1 \in (0, 2)$ is an interior point where $f$ attains its maximum and $f$ is differentiable at $1$, Fermat's theorem guarantees $f'(1) = 0$. (**A** is true.)
2. **(B) and (C):** At the left endpoint $x = 0$, only values $h > 0$ stay in $[0, 2]$. Since $f(h) < f(0)$ for all $h \in (0, 2]\setminus\{1\}$, we have:
   $$\frac{f(h) - f(0)}{h} < 0 \quad \text{for small } h > 0.$$
   Taking the limit as $h \to 0^+$ preserves weak inequality, yielding $f'(0) \le 0$. (**C** is true.) It need not equal $0$: e.g., $f(x) = -x(x-1)^2$ on $[0, 2]$ satisfies $f(0) = f(1) = 0 > f(x)$ elsewhere, yet $f'(0) = -1 < 0$. (**B** is false.)
3. **(D):** For $f(x) = -x(x-1)^2$ on $[0, 2]$: $f(2) = -2$ and $f'(x) = -(x-1)(3x-1)$, so $f'(2) = -(1)(5) = -5 < 0$. Thus $f'(2) \ge 0$ is NOT necessary. (**D** is false.)""",
        "alt": [
            r"**Single counterexample for both (B) and (D):** $f(x) = -x(x-1)^2$ works on all of $[0, 2]$: $f(0) = f(1) = 0$, $f < 0$ everywhere else, $f'(0) = -1 < 0$, and $f'(2) = -5 < 0$.""",
        ],
        "mistake": r"""- **What goes wrong:** Forcing $f'(0) = 0$ at an endpoint extremum (Option **B**), or assuming $f(2)$ must be a local minimum (Option **D**).
- **How to avoid it:** Always draw a quick sketch from $x = 0$ down, up to touch $y = f(0)$ at $x = 1$, and sloping strictly downward at $x = 2$.""",
    },
    61: {
        "fast": r"""1. Interior max at $x = \frac{\pi}{6}$: $f'(\frac{\pi}{6}) = \alpha - \beta\sin\frac{\pi}{6} = \alpha - \frac{\beta}{2} = 0 \implies \beta = 2\alpha$.
2. Substitute into $f(\frac{\pi}{6}) = \frac{\pi}{6} + \sqrt{3}$: $\alpha\!\left(\frac{\pi}{6} + \sqrt{3}\right) = \frac{\pi}{6} + \sqrt{3} \implies \alpha = 1,\; \beta = 2$.
3. Verify max: $f''(\frac{\pi}{6}) = -2\cos\frac{\pi}{6} = -\sqrt{3} < 0$ ✓.
4. Compute $2\alpha + 3\beta = 2(1) + 3(2) = \mathbf{8}$.""",
        "standard": r"""1. Differentiate $f(x) = \alpha x + \beta\cos x$: $f'(x) = \alpha - \beta\sin x$.
2. Because $x = \frac{\pi}{6} \in (0, \frac{\pi}{2})$ is an interior local maximum, Fermat's theorem gives $f'\!\left(\frac{\pi}{6}\right) = 0$:
   $$\alpha - \beta\sin\frac{\pi}{6} = 0 \implies \alpha - \frac{\beta}{2} = 0 \implies \beta = 2\alpha.$$
3. Evaluate $f\!\left(\frac{\pi}{6}\right)$ and equate to $\frac{\pi + 6\sqrt{3}}{6} = \frac{\pi}{6} + \sqrt{3}$:
   $$\alpha\cdot\frac{\pi}{6} + \beta\cos\frac{\pi}{6} = \alpha\cdot\frac{\pi}{6} + (2\alpha)\cdot\frac{\sqrt{3}}{2} = \alpha\left(\frac{\pi}{6} + \sqrt{3}\right).$$
4. Cancelling the positive factor $\frac{\pi}{6} + \sqrt{3}$ gives $\alpha = 1$, and therefore $\beta = 2$.
5. Confirm it is a local maximum: $f''(x) = -\beta\cos x = -2\cos x$, so $f''\!\left(\frac{\pi}{6}\right) = -\sqrt{3} < 0$. ✓
6. Evaluate the target expression: $2\alpha + 3\beta = 2(1) + 3(2) = 8$.""",
        "alt": [
            r"**Coefficient matching:** In $\alpha\frac{\pi}{6} + \beta\frac{\sqrt{3}}{2} = \frac{\pi}{6} + \sqrt{3}$, matching the $\pi$ and $\sqrt{3}$ terms immediately suggests $\alpha = 1, \beta = 2$, which you verify satisfies $f'(\pi/6) = 0$.""",
        ],
        "mistake": r"""- **What goes wrong:** Swapping $\sin(\pi/6) = \frac{1}{2}$ and $\cos(\pi/6) = \frac{\sqrt{3}}{2}$, or forgetting to double $\alpha$ when getting $\beta$.
- **How to avoid it:** Always plug $(\alpha, \beta) = (1, 2)$ back into both $f'(\pi/6) = 0$ and $f(\pi/6) = \frac{\pi}{6} + \sqrt{3}$ as a 5-second sanity check.""",
    },
    62: {
        "fast": r"""- **(A) True:** For $x \neq 0$, $f(x) \ge 2x^4 > 0 = f(0) \implies$ strict global min at $x = 0$.
- **(B) True:** $\left|\frac{f(x) - 0}{x}\right| \le 4|x|^3 \to 0 \implies f'(0) = 0$.
- **(C) False & (D) True:** $f'(x) = 4x^3(3 + \cos\frac{1}{x}) + x^2\sin\frac{1}{x}$. On $x_n = \frac{1}{2n\pi - \pi/2} \to 0^+$, $\sin(1/x_n) = -1$ and $x_n^2 \gg x_n^3$, so $f'(x_n) < 0$!
- Answer: **A, B, D**.""",
        "standard": r"""1. **(A):** Since $-1 \le \cos(1/x) \le 1$, we have $2 \le 3 + \cos(1/x) \le 4$ for all $x \neq 0$. Thus $2x^4 \le f(x) \le 4x^4$ for all $x \neq 0$. Since $2x^4 > 0 = f(0)$ for $x \neq 0$, $f$ attains its strict global minimum at $x = 0$. (**A** is true.)
2. **(B):** For $h \neq 0$, $0 \le \left|\frac{f(h) - f(0)}{h}\right| \le 4|h|^3 \to 0$ as $h \to 0$. By Squeeze Theorem, $f'(0) = 0$. (**B** is true.)
3. **(D) and (C):** For $x \neq 0$, differentiate using the product and chain rules:
   $$f'(x) = 4x^3\left(3 + \cos\frac{1}{x}\right) + x^4\left(-\sin\frac{1}{x}\right)\left(-\frac{1}{x^2}\right) = 4x^3\left(3 + \cos\frac{1}{x}\right) + x^2\sin\frac{1}{x}.$$
   Evaluate along the sequence $x_n = \frac{1}{2n\pi - \pi/2} \to 0^+$ (so $\cos(1/x_n) = 0$ and $\sin(1/x_n) = -1$):
   $$f'(x_n) = 12x_n^3 - x_n^2 = x_n^2(12x_n - 1).$$
   For all $n \ge 1$, $x_n < \frac{1}{12}$ (actually for $n \ge 3$, $x_n \approx \frac{1}{17.3} < \frac{1}{12}$), so $f'(x_n) < 0$! Hence **D** is true, which immediately implies $f$ is NOT increasing on $[0, \delta)$ for any $\delta > 0$ (**C** is false).""",
        "alt": [
            r"**Comparison test for monotonicity:** Notice $f$ sits trapped between $2x^4$ and $4x^4$, yet wiggles rapidly enough between those parabolas to dip downward infinitely often as $x \to 0^+$.""",
        ],
        "mistake": r"""- **What goes wrong:** Assuming that having a strict global minimum at $x = 0$ (and $f(x) \ge 2x^4$) forces $f$ to be increasing on some interval $[0, \delta)$ (selecting **C**).
- **How to avoid it:** Always differentiate $x^p(c + \cos(1/x))$ — the chain rule drops the power by $2$ (from $x^4$ to $x^2\sin(1/x)$), dominating $x^3$ near $0$!""",
    },
    63: {
        "fast": r"""1. Critical points in $(-7, 28)$: $f'(x) = 2(x - 1)^{-1/3} - 1$ gives cusp **$x = 1$** ($f'$ DNE) and stationary **$x = 9$** ($x - 1 = 8$).
2. Evaluate at CPs + both endpoints:
   - $f(-7) = 3(-8)^{2/3} - (-8) = 12 + 8 = 20$
   - $f(1) = 0$
   - $f(9) = 3(8)^{2/3} - 8 = 12 - 8 = 4$
   - $f(28) = 3(27)^{2/3} - 27 = 27 - 27 = 0$
3. $M = 20$, $m = 0 \implies M - m = \mathbf{20}$.""",
        "standard": r"""1. Since $f(x) = 3(x - 1)^{2/3} - (x - 1)$ is continuous on the compact interval $[-7, 28]$, EVT guarantees global extrema exist at interior critical points or endpoints (Notes Pt 43).
2. Let $u = x - 1$, so $u \in [-8, 27]$ and $g(u) = 3u^{2/3} - u$. (Notice all values of $u$ are perfect cubes: $-8, 0, 8, 27$!)
3. Differentiate: $g'(u) = 3\cdot\frac{2}{3}u^{-1/3} - 1 = \frac{2}{u^{1/3}} - 1$.
   - $g'(u)$ DNE at $u = 0 \iff x = 1$.
   - $g'(u) = 0 \iff u^{1/3} = 2 \iff u = 8 \iff x = 9$.
4. Evaluate $g(u)$ at both CPs and both endpoints:
   - $u = -8$ ($x = -7$): $g(-8) = 3((-8)^{1/3})^2 - (-8) = 3(-2)^2 + 8 = 12 + 8 = 20$.
   - $u = 0$ ($x = 1$): $g(0) = 0$.
   - $u = 8$ ($x = 9$): $g(8) = 3(2)^2 - 8 = 12 - 8 = 4$.
   - $u = 27$ ($x = 28$): $g(27) = 3(3)^2 - 27 = 27 - 27 = 0$.
5. Compare $\{20, 0, 4, 0\}$: global max $M = 20$ (at $x = -7$), global min $m = 0$ (tied at $x = 1, 28$). Thus $M - m = 20$.""",
        "alt": [
            r"**Cubic substitution $w = (x - 1)^{1/3}$:** For $w \in [-2, 3]$, maximize/minimize the plain cubic $3w^2 - w^3$ — no fractional exponents or cusp worries!""",
        ],
        "mistake": r"""- **What goes wrong:** Dropping the endpoints $-7$ and $28$ (getting $M = 4$ instead of $20$), or mis-evaluating $(-8)^{2/3}$ as $-4$.
- **How to avoid it:** Always substitute $u = x - 1$ and remember $u^{2/3} = (u^{1/3})^2 \ge 0$ for every real $u$.""",
    },
    64: {
        "fast": r"""1. Note $f(0) = 0$ and $f(x) > 0$ for $x \neq 0$.
2. Divide top and bottom by $x^2$ and apply AM-GM:
   $$f(x) = \frac{1}{x^2 + 9/x^2} \le \frac{1}{2\sqrt{x^2 \cdot 9/x^2}} = \frac{1}{6}.$$
3. Equality holds at $x = \pm\sqrt{3}$. Rounded to 2 decimal places: $\mathbf{0.17}$.""",
        "standard": r"""1. For $x = 0$, $f(0) = 0$. For all $x \neq 0$, both $x^2 > 0$ and $9/x^2 > 0$.
2. Apply the AM-GM inequality to $a = x^2$ and $b = 9/x^2$:
   $$\frac{x^2 + 9/x^2}{2} \ge \sqrt{x^2 \cdot \frac{9}{x^2}} = \sqrt{9} = 3 \implies x^2 + \frac{9}{x^2} \ge 6.$$
3. Taking reciprocals reverses the inequality:
   $$f(x) = \frac{x^2}{x^4 + 9} = \frac{1}{x^2 + 9/x^2} \le \frac{1}{6}.$$
4. Equality occurs iff $x^2 = 9/x^2 \iff x^4 = 9 \iff x = \pm\sqrt{3} \in \mathbb{R}$.
5. Thus the global maximum value is $\frac{1}{6} = 0.1666\ldots \approx 0.17$.""",
        "alt": [
            r"**Calculus method:** $f'(x) = \frac{2x(x^4+9) - x^2(4x^3)}{(x^4+9)^2} = \frac{2x(9-x^4)}{(x^4+9)^2} = 0 \implies x = 0, \pm\sqrt{3}$, giving $f(\pm\sqrt{3}) = \frac{3}{9+9} = \frac{1}{6}$.""",
        ],
        "mistake": r"""- **What goes wrong:** Reporting the maximizer $x = \sqrt{3} \approx 1.73$ instead of the maximum **value** $f(\sqrt{3}) = \frac{1}{6} \approx 0.17$.
- **How to avoid it:** Always substitute $x^*$ back into $f(x)$ once you find the critical point.""",
    },
    65: {
        "fast": r"""1. Check derivative first: $f'(x) = 7x^6 - 2e^{-2x} + 4$.
2. On $[0, 5]$, $x^6 \ge 0$ and $e^{-2x} \le 1$, so $f'(x) \ge 0 - 2 + 4 = 2 > 0$ everywhere!
3. Strictly increasing $\implies$ global minimum is at left endpoint $x = 0$: $f(0) = 0 + 1 + 0 + 3 = \mathbf{4}$ (Option **C**).""",
        "standard": r"""1. Differentiate $f(x) = x^7 + e^{-2x} + 4x + 3$:
   $$f'(x) = 7x^6 - 2e^{-2x} + 4.$$
2. Bound $f'(x)$ from below on $[0, 5]$:
   - $7x^6 \ge 0$ for all $x \in [0, 5]$.
   - Because $x \ge 0$, $-2x \le 0 \implies 0 < e^{-2x} \le e^0 = 1 \implies -2e^{-2x} \ge -2$.
   - Therefore $f'(x) \ge 0 - 2 + 4 = 2 > 0$ for every $x \in [0, 5]$.
3. By LMVT, $f$ is strictly increasing on $[0, 5]$.
4. Hence its global minimum occurs uniquely at the left endpoint $x = 0$:
   $$f(0) = 0^7 + e^0 + 4(0) + 3 = 1 + 3 = 4.$$""",
        "alt": [
            r"**Termwise check on $x = 0$:** Every term $x^7, 4x, 3$ is minimized at $x = 0$, and $e^{-2x} + 4x$ is strictly increasing since its derivative $4 - 2e^{-2x} \ge 2 > 0$.""",
        ],
        "mistake": r"""- **What goes wrong:** Evaluating $e^0$ as $0$ (getting $f(0) = 3$, Option **B**), or wasting time trying to solve $7x^6 - 2e^{-2x} + 4 = 0$.
- **How to avoid it:** Always check whether $f'(x) > 0$ on the given interval **before** trying to solve $f'(x) = 0$!""",
    },
    66: {
        "fast": r"""1. Compute $f''(x) = 10 - 2\cos x + 4\sin(2x)$.
2. Bound from below: $f''(x) \ge 10 - 2 - 4 = 4 > 0$ for all $x \in \mathbb{R}$.
3. So $f'$ is strictly increasing with $f'(\pm\infty) = \pm\infty$ $\implies f'(x) = 0$ has a **unique** real root.
4. Hence $f$ has **exactly one** local (and global) minimum (Option **C**).""",
        "standard": r"""1. Compute the first and second derivatives:
   $$f'(x) = 10x - 2\sin x - 2\cos(2x), \qquad f''(x) = 10 - 2\cos x + 4\sin(2x).$$
2. Bound $f''(x)$ from below using $|\cos x| \le 1$ and $|\sin(2x)| \le 1$:
   $$f''(x) \ge 10 - 2(1) - 4(1) = 4 > 0 \quad \text{for all } x \in \mathbb{R}.$$
3. Therefore $f'$ is **strictly increasing** on $\mathbb{R}$, so $f'(x) = 0$ has **at most one** real root.
4. Since $|2\sin x + 2\cos(2x)| \le 4$ while $10x \to \pm\infty$, we have $\lim_{x\to -\infty} f'(x) = -\infty$ and $\lim_{x\to +\infty} f'(x) = +\infty$. By IVT, $f'(x) = 0$ has **at least one** real root $c$.
5. Combining gives a **unique** critical point $c$, and since $f''(c) \ge 4 > 0$, $c$ is the unique local (and global) minimum. (**C** is true.)""",
        "alt": [
            r"**Coercivity + strict convexity shortcut:** $f'' \ge 4 > 0$ ensures no local max can exist and at most 1 local min; $f(x) \ge 5x^2 - 3 \to +\infty$ as $|x|\to\infty$ guarantees a global min exists!""",
        ],
        "mistake": r"""- **What goes wrong:** Assuming oscillating trig terms $2\cos x - \sin(2x)$ automatically create infinitely many wiggles / local minima (Option **D**).
- **How to avoid it:** Always compute $f''(x)$ when you see $ax^2 + (\text{bounded trig})$ — if $2a$ beats the max trig amplitude, $f$ is globally strictly convex!""",
    },
    67: {
        "fast": r"""1. Candidate roots of $f''(x) = (x - 1)^2(x + 2)(x - 3)^3$: $x = -2, 1, 3$.
2. Apply odd/even multiplicity sign-change rule:
   - $x = -2$ (multiplicity $1$, odd) $\implies$ sign change $\implies$ **inflection**.
   - $x = 1$ (multiplicity $2$, even) $\implies$ NO sign change $\implies$ **NOT** inflection.
   - $x = 3$ (multiplicity $3$, odd) $\implies$ sign change $\implies$ **inflection**.
3. Exact count $= \mathbf{2}$.""",
        "standard": r"""1. Because $f$ is a polynomial, $f''$ is continuous everywhere, so points of inflection occur **exclusively** where $f''(x)$ changes sign.
2. Find the sign of $f''(x) = (x - 1)^2(x + 2)(x - 3)^3$ on each of the four open intervals:
   - $x < -2$: $(+)(-)(-) = +$.
   - $-2 < x < 1$: $(+)(+)(-) = -$. (Sign changes $+ \to -$ at **$x = -2$** ✓)
   - $1 < x < 3$: $(+)(+)(-) = -$. (No sign change at **$x = 1$** ✗)
   - $x > 3$: $(+)(+)(+) = +$. (Sign changes $- \to +$ at **$x = 3$** ✓)
3. Thus $f$ has exactly $2$ points of inflection (at $x = -2$ and $x = 3$).""",
        "alt": [
            r"**Test points check:** Check $f''(-3) > 0$, $f''(0) < 0$, $f''(2) < 0$, $f''(4) > 0$ — confirms sign changes at $-2$ and $3$ only.""",
        ],
        "mistake": r"""- **What goes wrong:** Counting every distinct root of $f''(x) = 0$ (answering $3$) without checking whether $f''$ actually changes sign across $x = 1$.
- **How to avoid it:** Always draw a quick sign chart for $f''$ (or check odd vs even multiplicity of each factor).""",
    },
    68: {
        "fast": r"""Check continuity at the point **and** sign change of $f''$ (Notes Pt 44):
- $f_1 = (x - 1)^{1/3}$ at $1$: continuous, $f_1''$ flips $+ \to -$ $\implies$ **inflection** ✓.
- $f_2 = 1/x$ at $0$: NOT in domain (vertical asymptote) $\implies$ **NO** ✗.
- $f_3 = x|x|$ at $0$: continuous, $f_3''$ flips $-2 \to +2$ $\implies$ **inflection** ✓.
- $f_4 = (x - 2)^4$ at $2$: $f_4'' = 12(x-2)^2 \ge 0$ (no sign change) $\implies$ **NO** ✗.
- Answer: **B** (Only $f_1$ and $f_3$).""",
        "standard": r"""1. **$f_1(x) = (x - 1)^{1/3}$ at $x = 1$:** $f_1$ is continuous at $1$ ($f_1(1) = 0$). For $x \neq 1$, $f_1'(x) = \frac{1}{3}(x-1)^{-2/3}$ and $f_1''(x) = -\frac{2}{9}(x-1)^{-5/3}$. For $x < 1$, $(x-1)^{-5/3} < 0 \implies f_1'' > 0$ (concave up); for $x > 1$, $f_1'' < 0$ (concave down). Concavity flips at a point on the graph $\implies$ **inflection point** (with vertical tangent).
2. **$f_2(x) = 1/x$ at $x = 0$:** Although $f_2''(x) = 2/x^3$ is negative for $x < 0$ and positive for $x > 0$, $x = 0$ is **not** in the domain of $f_2$ (no point $(0, f_2(0))$ exists on the graph!). Hence **NOT** a point of inflection.
3. **$f_3(x) = x|x|$ at $x = 0$:** Continuous at $0$. For $x < 0$, $f_3(x) = -x^2 \implies f_3''(x) = -2 < 0$; for $x > 0$, $f_3(x) = x^2 \implies f_3''(x) = +2 > 0$. Concavity flips $- \to +$ right through $(0, 0)$ $\implies$ **inflection point** (even though $f_3''(0)$ DNE!).
4. **$f_4(x) = (x - 2)^4$ at $x = 2$:** $f_4''(x) = 12(x - 2)^2 \ge 0$ on both sides of $2$ (no sign change; local minimum). Hence **NOT** an inflection point.""",
        "alt": [
            r"**Definition check:** A point $(c, f(c))$ is an inflection point iff $c$ is in the domain, $f$ is continuous at $c$, and concavity flips across $c$ — neither $f'(c)$ nor $f''(c)$ is required to exist!""",
        ],
        "mistake": r"""- **What goes wrong:** Including $f_2 = 1/x$ because $2/x^3$ changes sign across $0$ (Option **C**), or rejecting $f_1, f_3$ because $f''$ doesn't exist there.
- **How to avoid it:** Always check "$c \in \text{domain}$ and $f$ continuous at $c$" first, then check concavity sign change.""",
    },
    69: {
        "fast": r"""- **(A) False:** $f(x) = x^4$ has $f''(0) = 0$ with NO sign change (local min, not inflection).
- **(B) True:** $f'' > 0 \implies f'$ strictly increasing $\implies f'(x) = 0$ has at most $1$ real root.
- **(C) True:** Convexity puts the graph on or above its tangent line at $0$: $f(x) = f(0) + f'(0)x + \frac{f''(c)}{2}x^2 \ge f(0) + f'(0)x$.
- **(D) False:** $f(x) = x^3 + x$ has an inflection at $x = 0$ with $f'(0) = 1 \neq 0$.
- Answer: **B, C**.""",
        "standard": r"""1. **(A):** Counterexample: $f(x) = x^4$ satisfies $f''(0) = 0$, yet $f''(x) = 12x^2 \ge 0$ everywhere, so $(0, 0)$ is a strict global minimum, not an inflection point. (**A** is false.)
2. **(B):** Since $f''(x) > 0$ for all $x \in \mathbb{R}$, $f'$ is strictly increasing on $\mathbb{R}$. A strictly increasing function can take the value $0$ at most once. Because $f$ is differentiable everywhere, critical points are precisely zeros of $f'$, so $f$ has at most one critical point. (**B** is true.)
3. **(C):** For any $x \neq 0$, Taylor's theorem with Lagrange remainder at $a = 0$ gives $f(x) = f(0) + f'(0)x + \frac{f''(c)}{2}x^2$ for some $c$ between $0$ and $x$. Since $f''(c) \ge 0$ and $x^2 \ge 0$, we have $\frac{f''(c)}{2}x^2 \ge 0$, so $f(x) \ge f(0) + f'(0)x$. (At $x = 0$, equality holds.) (**C** is true.)
4. **(D):** Counterexample: $f(x) = x^3 + x$ has $f''(x) = 6x$ (flips sign at $x = 0$, so $(0, 0)$ IS an inflection point), yet $f'(0) = 1 \neq 0$. (**D** is false.)""",
        "alt": [
            r"**For (C), LMVT view:** $f'' \ge 0 \implies f'$ is non-decreasing, so $g(x) = f(x) - f(0) - f'(0)x$ has $g' = f'(x) - f'(0)$ negative for $x<0$ and positive for $x>0$, giving min $g(0) = 0$.""",
        ],
        "mistake": r"""- **What goes wrong:** Confusing "point of inflection" with "horizontal inflection point" ($f'(c) = 0$) in (D), or skipping the sign-change test in (A).
- **How to avoid it:** Keep $x^4$ (for A) and $x^3 + x$ (for D) as instant mental counterexamples.""",
    },
    70: {
        "fast": r"""1. Compute $f''(x) = 12x^2 + 6\lambda x + 12 = 6(2x^2 + \lambda x + 2)$.
2. With leading coefficient $+2 > 0$, quadratic $2x^2 + \lambda x + 2 > 0$ for all $x \in \mathbb{R}$ iff $\Delta < 0$.
3. Solve $\lambda^2 - 4(2)(2) < 0 \iff \lambda^2 < 16 \iff \lambda \in \mathbf{(-4, 4)}$ (Option **A**).""",
        "standard": r"""1. Differentiate twice:
   - $f'(x) = 4x^3 + 3\lambda x^2 + 12x + 5$.
   - $f''(x) = 12x^2 + 6\lambda x + 12 = 6(2x^2 + \lambda x + 2)$.
2. We need $f''(x) > 0$ **strictly** for every $x \in \mathbb{R}$, which is equivalent to the upward-opening quadratic $q(x) = 2x^2 + \lambda x + 2$ having no real roots (neither crossing nor touching the $x$-axis).
3. Compute its discriminant: $\Delta = \lambda^2 - 4(2)(2) = \lambda^2 - 16$.
4. Require $\Delta < 0$: $\lambda^2 < 16 \iff -4 < \lambda < 4$.
5. Check endpoints $\lambda = \pm 4$: when $\lambda = 4$, $f''(x) = 12(x + 1)^2$, which equals $0$ at $x = -1$ (violating strict positivity $f''(x) > 0$!). Thus the exact set is $(-4, 4)$.""",
        "alt": [
            r"**Completing the square:** $2x^2 + \lambda x + 2 = 2\!\left(x + \frac{\lambda}{4}\right)^2 + 2 - \frac{\lambda^2}{8} > 0 \iff \frac{\lambda^2}{8} < 2 \iff |\lambda| < 4$.""",
        ],
        "mistake": r"""- **What goes wrong:** Picking the closed interval $[-4, 4]$ (Option **B**), which includes the double-root cases where $f''(\mp 1) = 0$.
- **How to avoid it:** Always match strict vs non-strict inequality: $f'' > 0 \iff \Delta < 0$ (open interval), $f'' \ge 0 \iff \Delta \le 0$ (closed interval).""",
    },
    71: {
        "fast": r"""1. **Test $f(x, y) = \frac{x^3 y^2}{x^6 + y^4}$:** Balance denominator powers with $y^2 = m x^3$ ($x > 0$):
   $$f = \frac{m x^6}{(1 + m^2)x^6} = \frac{m}{1 + m^2} \quad (\text{depends on } m) \implies \text{DNE!}$$
2. **Test $g(x, y) = \frac{x^2 + y^2}{x + y}$:** Approach zero-denominator line via $y = -x + kx^2$ ($k \neq 0$):
   $$g = \frac{2x^2 - 2kx^3 + k^2 x^4}{kx^2} \to \frac{2}{k} \quad (\text{depends on } k) \implies \text{DNE!}$$
3. Answer: **D** (neither has a limit at $(0, 0)$).""",
        "standard": r"""1. **For $f(x, y) = \frac{x^3 y^2}{x^6 + y^4}$:** Note that along every straight line $y = mx$, $f = \frac{m^2 x^5}{x^6 + m^4 x^4} = \frac{m^2 x}{x^2 + m^4} \to 0$ (deceptive!). Instead choose a curved path that matches the degree of $x^6$ and $y^4$: set $y = m x^{3/2}$ for $x > 0$ and $m > 0$. Then:
   $$f(x, m x^{3/2}) = \frac{x^3 (m^2 x^3)}{x^6 + m^4 x^6} = \frac{m^2}{1 + m^4}.$$
   For $m = 0$ this is $0$; for $m = 1$ this is $\frac{1}{2}$. Since $0 \neq \frac{1}{2}$, $\lim_{(x,y)\to(0,0)} f$ DNE.
2. **For $g(x, y) = \frac{x^2 + y^2}{x + y}$:** Along every straight line $y = mx$ ($m \neq -1$), $g = \frac{(1+m^2)x}{1+m} \to 0$ (deceptive again!). Approach along a curve tangent to the zero-denominator line $x + y = 0$: set $y = -x + kx^2$ ($k \neq 0$). Then $x + y = kx^2$ and $x^2 + y^2 = 2x^2 + O(x^3)$, so:
   $$g(x, -x + kx^2) = \frac{2x^2 - 2kx^3 + k^2 x^4}{kx^2} = \frac{2}{k} - 2x + kx^2 \to \frac{2}{k} \quad (x \to 0).$$
   Different values of $k$ yield different limits (e.g., $k = 1 \to 2$, $k = 2 \to 1$), so $\lim_{(x,y)\to(0,0)} g$ DNE.
3. Hence **D** is true.""",
        "alt": [
            r"**For $g$, unboundedness shortcut:** Fix $y = -x + x^3$; then $g \sim \frac{2}{x} \to \pm\infty$, instantly showing no finite limit exists!""",
        ],
        "mistake": r"""- **What goes wrong:** Testing only straight lines $y = mx$ (along which **both** $f$ and $g$ give $0$) and picking Option **A**.
- **How to avoid it:** Always balance unequal powers with $y^d = mx^c$, and always probe near any zero-denominator line like $x + y = 0$ with $y = -x + kx^2$.""",
    },
    72: {
        "fast": r"""1. Convert to polar ($x = r\cos\theta, y = r\sin\theta$):
   $$\frac{|x|^3 |y|^p}{x^6 + y^6} = r^{p - 3} \cdot \frac{|\cos\theta|^3 |\sin\theta|^p}{\cos^6\theta + \sin^6\theta} = r^{p - 3} K(\theta).$$
2. Since $\cos^6\theta + \sin^6\theta \ge \frac{1}{4}$, $K(\theta)$ is bounded and non-constant.
3. Limit exists (and equals $0$) iff $p - 3 > 0 \iff p > 3 \implies p_0 = \inf(3, \infty) = \mathbf{3}$.""",
        "standard": r"""1. Substitute $x = r\cos\theta$ and $y = r\sin\theta$ ($r > 0$):
   $$f(x, y) = \frac{r^{3+p}|\cos\theta|^3|\sin\theta|^p}{r^6(\cos^6\theta + \sin^6\theta)} = r^{p - 3} K(\theta).$$
2. Check boundedness of $K(\theta)$: by convexity (or setting $u = \cos^2\theta \in [0, 1]$ and minimizing $u^3 + (1-u)^3$), the minimum of $\cos^6\theta + \sin^6\theta$ is $\frac{1}{4}$ (at $\theta = \frac{\pi}{4}$). Thus $0 \le K(\theta) \le 4$ for all $\theta$.
3. Analyze the three cases for $p - 3$:
   - **$p > 3$:** $0 \le |f(x,y)| \le 4 r^{p-3} \to 0$ as $r \to 0$, so the limit exists and equals $0$.
   - **$p = 3$:** $f = K(\theta)$ depends on $\theta$ (e.g., $\theta = 0$ gives $0$, $\theta = \frac{\pi}{4}$ gives $1$), so the limit DNE.
   - **$p < 3$:** Along $\theta = \frac{\pi}{4}$, $f = r^{p-3} \to +\infty$, so the limit DNE.
4. Hence the limit exists iff $p \in (3, \infty)$, whose infimum is $p_0 = 3$.""",
        "alt": [
            r"**AM-GM degree shortcut:** $x^6 + y^6 \ge 2|x|^3|y|^3$, so for $p = 3$ the ratio reaches $\frac{1}{2}$ along $y = x$; for $p > 3$ it is bounded by $\frac{1}{2}|y|^{p-3} \to 0$!""",
        ],
        "mistake": r"""- **What goes wrong:** Forgetting to sum the numerator degrees ($3 + p$) against denominator degree $6$, or thinking $p = 3$ works because it stays bounded.
- **How to avoid it:** Always remember the polar exponent rule: existence requires $\deg(\text{num}) - \deg(\text{den}) > 0$ (strictly!).""",
    },
    73: {
        "fast": r"""- **(A) & (D) True:** $\frac{\sin(3r^2)}{r^2} \to 3$, and $|2x\sin(5/y)| \le 2|x| \to 0 \implies e^{2x\sin(5/y)} \to e^0 = 1$ (same on $y=0$ branch). Limit $= 3 \implies \alpha = 3$.
- **(B) False:** $\lim_{x\to 0}\lim_{y\to 0}\frac{x^2-y^2}{x^2+y^2} = +1$, while $\lim_{y\to 0}\lim_{x\to 0}\frac{x^2-y^2}{x^2+y^2} = -1$ (NOT equal!).
- **(C) True:** In polar, $|k(x,y)| = r\frac{|\cos\theta\sin\theta|}{|\cos\theta|+|\sin\theta|} \le r \to 0$.
- Answer: **A, C, D**.""",
        "standard": r"""1. **(A) and (D):** Write $r^2 = x^2 + y^2$. For $y \neq 0$, $f(x, y) = 3 \cdot \frac{\sin(3r^2)}{3r^2} \cdot e^{2x\sin(5/y)}$.
   - As $(x, y) \to (0, 0)$, $3r^2 \to 0$, so $\frac{\sin(3r^2)}{3r^2} \to 1$.
   - Meanwhile $|2x\sin(5/y)| \le 2|x| \le 2r \to 0$, so by Squeeze Theorem $2x\sin(5/y) \to 0$, and by continuity of $e^t$, $e^{2x\sin(5/y)} \to e^0 = 1$.
   - On the $y = 0, x \neq 0$ branch, $f(x, 0) = 3\cdot\frac{\sin(3x^2)}{3x^2} \to 3$ as well.
   Thus $\lim_{(x,y)\to(0,0)} f(x, y) = 3$, and $f$ is continuous at $(0,0)$ iff $\alpha = 3$. (**A** and **D** are true.)
2. **(B):** Compute both iterated limits for $h(x, y) = \frac{x^2 - y^2}{x^2 + y^2}$:
   - $\lim_{x\to 0}\left(\lim_{y\to 0}\frac{x^2 - y^2}{x^2 + y^2}\right) = \lim_{x\to 0}(1) = 1$.
   - $\lim_{y\to 0}\left(\lim_{x\to 0}\frac{x^2 - y^2}{x^2 + y^2}\right) = \lim_{y\to 0}(-1) = -1$.
   They exist, but $1 \neq -1$! (**B** is false.)
3. **(C):** Using polar coordinates, $|k(x, y)| = r\frac{|\cos\theta|\,|\sin\theta|}{|\cos\theta| + |\sin\theta|}$. Since $|\cos\theta| + |\sin\theta| \ge 1$ (squaring gives $1 + |\sin 2\theta| \ge 1$) and $|\cos\theta\sin\theta| \le \frac{1}{2}$, we get $|k| \le \frac{r}{2} \to 0$. (**C** is true.)""",
        "alt": [
            r"**For (C), direct inequality:** Notice $\frac{|x|}{|x|+|y|} \le 1$ immediately gives $|k(x, y)| \le |y| \to 0$ — no polar coordinates even needed!""",
        ],
        "mistake": r"""- **What goes wrong:** Dropping the factor of $3$ in $\frac{\sin(3r^2)}{r^2}$, or assuming $e^{2x\sin(5/y)}$ has no limit simply because $\sin(5/y)$ oscillates.
- **How to avoid it:** Bound every oscillatory term multiplied by $x$ or $y$ using $|\sin(\cdot)| \le 1$ before taking the limit.""",
    },
    74: {
        "fast": r"""Test each function (Notes Pt 50):
- $f_1$: along $y = x$, $f_1(x, x) = \frac{x}{2} \to \infty$ (unbounded).
- $f_2$: simplifies to $x - y$ for $x + y \neq 0$ (unbounded).
- **$f_3$:** By AM-GM, $x^6 + y^2 \ge 2|x^3 y|$, so $|f_3(x, y)| \le \frac{1}{2}$ everywhere (**bounded**!).
- $f_4$: put $y = 1, x \to -1$: $\frac{-3}{x+1} \to \pm\infty$ (unbounded).
- Answer: **C**.""",
        "standard": r"""1. **(A) $f_1(x, y) = \frac{x^2 y}{x^2 + y^2}$:** Homogeneous of degree $3 - 2 = 1 > 0$. Setting $y = x$ gives $f_1(x, x) = \frac{x^3}{2x^2} = \frac{x}{2}$, which tends to $+\infty$ as $x \to +\infty$. Unbounded.
2. **(B) $f_2(x, y) = \frac{x^2 - y^2}{x + y}$:** For $x + y \neq 0$, factor numerator: $f_2(x, y) = x - y$. Setting $y = 0$ gives $f_2(x, 0) = x \to \infty$. Unbounded.
3. **(C) $f_3(x, y) = \frac{x^3 y}{x^6 + y^2}$:** Since $x^6 = (x^3)^2 \ge 0$ and $y^2 \ge 0$, apply $(|x^3| - |y|)^2 \ge 0$:
   $$x^6 + y^2 \ge 2|x^3 y| \implies \left|\frac{x^3 y}{x^6 + y^2}\right| \le \frac{1}{2}$$
   for all $(x, y) \neq (0, 0)$. Since $f_3(0, 0) = 0$, $|f_3| \le \frac{1}{2}$ on ALL of $\mathbb{R}^2$! (**Bounded!**)
4. **(D) $f_4(x, y) = \frac{x - 2y}{x + y}$:** Approach a zero of the denominator by fixing $y = 1$ and letting $x \to -1^+$: $f_4(x, 1) = \frac{x - 2}{x + 1} \sim \frac{-3}{x + 1} \to -\infty$. Unbounded.""",
        "alt": [
            r"**For $f_3$, note the twist:** $\lim_{(x,y)\to(0,0)} f_3$ DNE (take $y = x^3 \to \frac{1}{2}$ vs $y = 0 \to 0$), yet $f_3$ IS globally **bounded**! Boundedness $\neq$ limit exists!""",
        ],
        "mistake": r"""- **What goes wrong:** Rejecting $f_3$ because its limit at $(0, 0)$ does not exist, or guessing $f_4$ is bounded because it has degree $0$.
- **How to avoid it:** Always check $(a - b)^2 \ge 0$ (AM-GM) for sums of two even powers in the denominator, and always probe denominator zeros for degree-$0$ rationals.""",
    },
    75: {
        "fast": r"""Fix $y$ first (slice horizontally) before differentiating w.r.t. $x$:
1. At $(0, 0)$: set $y = 0 \implies f(x, 0) = |x\cdot 0| + 2x = 2x$ (smooth!) $\implies f_x(0, 0) = 2$ **exists**.
2. At $(0, 2)$: set $y = 2 \implies f(x, 2) = 2|x| + 2x - 6$ (sharp corner at $x = 0$!) $\implies f_x(0, 2)$ **does NOT exist**.
3. Answer: **A**.""",
        "standard": r"""1. Recall the definition of $f_x(a, b) = \lim_{h\to 0}\frac{f(a + h, b) - f(a, b)}{h}$: the second variable is held **identically fixed** at $b$.
2. **At $(0, 0)$ ($b = 0$):**
   $$f_x(0, 0) = \lim_{h\to 0}\frac{f(h, 0) - f(0, 0)}{h} = \lim_{h\to 0}\frac{(|h\cdot 0| + 2h - 0) - 0}{h} = \lim_{h\to 0}\frac{2h}{h} = 2.$$
   The limit exists and equals $2$.
3. **At $(0, 2)$ ($b = 2$):**
   $$f_x(0, 2) = \lim_{h\to 0}\frac{f(h, 2) - f(0, 2)}{h} = \lim_{h\to 0}\frac{(2|h| + 2h - 6) - (-6)}{h} = \lim_{h\to 0}\left(2\frac{|h|}{h} + 2\right).$$
   - Right-hand limit ($h \to 0^+$): $2(1) + 2 = 4$.
   - Left-hand limit ($h \to 0^-$): $2(-1) + 2 = 0$.
   Since $4 \neq 0$, $f_x(0, 2)$ does NOT exist. (**A** is true.)""",
        "alt": [
            r"**Geometric picture:** $|xy|$ vanishes identically along both coordinate axes, so it looks completely flat along $y = 0$, yet has a V-shaped crease along every line $y = b \neq 0$!""",
        ],
        "mistake": r"""- **What goes wrong:** Seeing $|xy|$ and assuming $f_x$ fails at $(0, 0)$ (picking **B** or **D**).
- **How to avoid it:** Always substitute the constant $y = b$ into $f(x, y)$ **first**, then differentiate the resulting 1-variable function!""",
    },
    76: {
        "fast": r"""1. **Continuity:** $|f(x, y)| \le \sqrt{x^2 + y^2} = r \to 0 = f(0, 0)$ $\implies$ **continuous** at $(0, 0)$.
2. **Partials:** Along $y = 0$, $\frac{f(h, 0) - 0}{h} = \frac{|h|}{h}\cos\!\left(\frac{1}{|h|}\right)$, which oscillates as $h \to 0$ $\implies f_x(0,0)$ DNE (and $f_y(0,0)$ DNE by symmetry).
3. Answer: **B**.""",
        "standard": r"""1. **Check continuity at $(0, 0)$:** Put $r = \sqrt{x^2 + y^2}$. Since $|\cos(1/r)| \le 1$, for all $(x, y) \neq (0, 0)$:
   $$0 \le |f(x, y)| = r\left|\cos\frac{1}{r}\right| \le r.$$
   As $(x, y) \to (0, 0)$, $r \to 0$, so by Squeeze Theorem $\lim_{(x,y)\to(0,0)} f(x, y) = 0 = f(0, 0)$. Thus $f$ is continuous at $(0, 0)$.
2. **Check $f_x(0, 0)$:** Use first principles along $y = 0$:
   $$f_x(0, 0) = \lim_{h\to 0}\frac{f(h, 0) - f(0, 0)}{h} = \lim_{h\to 0}\frac{\sqrt{h^2}\cos(1/\sqrt{h^2})}{h} = \lim_{h\to 0}\frac{|h|}{h}\cos\!\left(\frac{1}{|h|}\right).$$
   Take $h_n = \frac{1}{2n\pi} \to 0^+$ (gives $+1$) and $k_n = \frac{1}{(2n+1)\pi} \to 0^+$ (gives $-1$). Since $+1 \neq -1$, $f_x(0, 0)$ does NOT exist.
3. By symmetry ($f(x, y) = f(y, x)$), $f_y(0, 0)$ also does NOT exist. Hence **B** is true.""",
        "alt": [
            r"**1D slice check:** Restricted to the $x$-axis, $f(x, 0) = |x|\cos(1/|x|)$, which is the classic continuous-but-oscillating-derivative function at $0$!""",
        ],
        "mistake": r"""- **What goes wrong:** Forgetting $\sqrt{h^2} = |h|$ (writing $h$), or confusing $r\cos(1/r)$ (partials DNE) with $r^2\cos(1/r)$ (partials exist and equal $0$, and even differentiable!).
- **How to avoid it:** For $r^\alpha\cos(1/r)$ at $(0,0)$: continuous iff $\alpha > 0$; partials exist (and diff.) iff $\alpha > 1$.""",
    },
    77: {
        "fast": r"""- **(A) False:** Along $y = mx$, $f(x, mx) = \frac{2m}{1 + m^2}$ depends on $m \implies$ limit DNE $\implies$ NOT continuous.
- **(B) & (C) True:** On both axes $f(h, 0) = f(0, k) = 0 \implies f_x(0, 0) = 0$ and $f_y(0, 0) = 0$.
- **(D) True:** Not continuous $\implies$ NOT differentiable.
- Answer: **B, C, D**.""",
        "standard": r"""1. **(A) Continuity at $(0, 0)$:** Along the line $y = mx$ ($x \neq 0$), $f(x, mx) = \frac{2mx^2}{x^2 + m^2 x^2} = \frac{2m}{1 + m^2}$. For $m = 0$ the limit is $0$; for $m = 1$ the limit is $1$. Since $0 \neq 1$, the 2D limit DNE, so $f$ is discontinuous at $(0, 0)$. (**A** is false.)
2. **(B) Partial $f_x(0, 0)$:** Along $y = 0$, $f(h, 0) = \frac{0}{h^2} = 0$ for all $h \neq 0$, and $f(0, 0) = 0$. Thus $f_x(0, 0) = \lim_{h\to 0}\frac{0 - 0}{h} = 0$. (**B** is true.)
3. **(C) Partial $f_y(0, 0)$:** By exact symmetry, $f(0, k) = 0$ for all $k$, so $f_y(0, 0) = 0$. (**C** is true.)
4. **(D) Differentiability at $(0, 0)$:** Since differentiability implies continuity, and $f$ is NOT continuous at $(0, 0)$, $f$ cannot be differentiable at $(0, 0)$. (**D** is true.)""",
        "alt": [
            r"**Quick conceptual rule:** Remember $\text{not conts.} \implies \text{not diff.}$, whereas $\text{not conts.} \not\Rightarrow f_x, f_y \text{ DNE}$ (partials only peek along the two axes!).""",
        ],
        "mistake": r"""- **What goes wrong:** Assuming a function that isn't even continuous at $(0, 0)$ cannot have partial derivatives at $(0, 0)$ (skipping **B** and **C**).
- **How to avoid it:** Always compute $f_x(0,0)$ and $f_y(0,0)$ directly from the two axis slices $f(h,0)$ and $f(0,k)$.""",
    },
    78: {
        "fast": r"""Compute both partials at $(0, 0)$ by first principles (Notes Pt 51):
1. $f_x(0, 0) = \lim_{h\to 0}\frac{f(h, 0)}{h} = \lim_{h\to 0}\frac{3h^3/h^2}{h} = 3$.
2. $f_y(0, 0) = \lim_{k\to 0}\frac{f(0, k)}{k} = \lim_{k\to 0}\frac{-5k^3/k^2}{k} = -5$.
3. Compute $2f_x(0, 0) - f_y(0, 0) = 2(3) - (-5) = \mathbf{11}$.""",
        "standard": r"""1. Because $f$ is defined piecewise at $(0, 0)$, we must use limit definitions (first principles) — not the quotient rule.
2. **Compute $f_x(0, 0)$:** Set $y = 0, x = h \neq 0$:
   $$f(h, 0) = \frac{3h^3 - 0 + 0}{h^2 + 0} = 3h \implies f_x(0, 0) = \lim_{h\to 0}\frac{3h - 0}{h} = 3.$$
3. **Compute $f_y(0, 0)$:** Set $x = 0, y = k \neq 0$:
   $$f(0, k) = \frac{0 - 5k^3 + 0}{0 + k^2} = -5k \implies f_y(0, 0) = \lim_{k\to 0}\frac{-5k - 0}{k} = -5.$$
   Notice the cross term $2x^2 y$ vanishes on **both** axes, so it contributes nothing to $f_x(0,0)$ or $f_y(0,0)$.
4. Evaluate $2f_x(0, 0) - f_y(0, 0) = 2(3) - (-5) = 6 + 5 = 11$.""",
        "alt": [
            r"**Degree-1 homogeneity shortcut:** On the $x$-axis only the $x^3/x^2$ coefficient survives ($f_x(0,0) = 3$); on the $y$-axis only the $y^3/y^2$ coefficient survives ($f_y(0,0) = -5$)!""",
        ],
        "mistake": r"""- **What goes wrong:** Dropping the minus sign in $2(3) - (-5)$ (getting $1$ instead of $11$), or wasting time computing the full 2D quotient rule.
- **How to avoid it:** Always substitute $y = 0$ (or $x = 0$) **before** dividing by $h$ (or $k$).""",
    },
    79: {
        "fast": r"""- **(A) True:** In polar, $f = r\cos\theta\sin\theta(\cos\theta - \sin\theta) \implies |f| \le 2r \to 0 = f(0, 0)$.
- **(B) True:** $f(h, 0) = f(0, k) = 0 \implies f_x(0, 0) = f_y(0, 0) = 0$.
- **(D) True:** $\frac{\Delta f - df}{r} = \cos\theta\sin\theta(\cos\theta - \sin\theta)$ depends on $\theta$ (not $0$) $\implies$ NOT diff. at $(0, 0)$.
- **(C) False:** Continuous partials at $(0,0)$ would force differentiability (contradicting D!); directly, $f_x(x,0) = 0$ vs $f_x(x,x) = \frac{1}{2}$!
- Answer: **A, B, D**.""",
        "standard": r"""1. **(A) Continuity:** Away from $(0, 0)$, $f$ is a rational function with non-vanishing denominator, hence continuous. At $(0, 0)$, polar coordinates give $f = r\cos\theta\sin\theta(\cos\theta - \sin\theta)$. Since $|\cos\theta\sin\theta(\cos\theta - \sin\theta)| \le 2$, $|f| \le 2r \to 0 = f(0, 0)$. Thus $f$ is continuous on all of $\mathbb{R}^2$. (**A** is true.)
2. **(B) Partials at $(0, 0)$:** Along $y = 0$, $f(h, 0) = 0 \implies f_x(0, 0) = 0$. Along $x = 0$, $f(0, k) = 0 \implies f_y(0, 0) = 0$. (**B** is true.)
3. **(D) Differentiability at $(0, 0)$:** Here $\Delta f = f(h, k)$ and $df = 0\cdot h + 0\cdot k = 0$. In polar ($h = r\cos\theta, k = r\sin\theta$):
   $$\frac{\Delta f - df}{\sqrt{h^2 + k^2}} = \frac{r\cos\theta\sin\theta(\cos\theta - \sin\theta)}{r} = \cos\theta\sin\theta(\cos\theta - \sin\theta).$$
   For $\theta = 0$ this is $0$; for $\theta = \frac{\pi}{2}$ it is $0$; for $\theta = \frac{\pi}{6}$ it is $\frac{\sqrt{3}}{4}\bigl(\frac{\sqrt{3}-1}{2}\bigr) \neq 0$. Thus the limit is NOT $0$, so $f$ is NOT differentiable at $(0, 0)$. (**D** is true.)
4. **(C) Continuity of $f_x$ at $(0, 0)$:** By the contrapositive of the sufficient condition ($C^1 \implies$ diff.), since $f$ is not differentiable at $(0, 0)$ and $f_y$ behaves symmetrically, $f_x$ cannot be continuous at $(0, 0)$. (Explicitly: $f_x(x, 0) = 0$, whereas along $y = x$, $f_x(x, x) = \lim_{h\to 0}\frac{f(x+h,x) - 0}{h} = \frac{1}{2}$.) (**C** is false.)""",
        "alt": [
            r"**Degree rule:** $\deg(\text{num}) - \deg(\text{den}) = 3 - 2 = 1$: continuous ($1 > 0$) with partials existing, yet **NOT** differentiable ($1 \not> 1$)!""",
        ],
        "mistake": r"""- **What goes wrong:** Assuming continuity + existence of both partials implies differentiability (skipping **D** and selecting **C**).
- **How to avoid it:** Always check the polar differentiability limit $\frac{\Delta f - df}{r} \to 0$ explicitly.""",
    },
    80: {
        "fast": r"""Note the piecewise branch is the entire line $y = 0$, so $f(x, 0) = 0 \implies f_x(x, 0) = 0$.
- **(A) True:** $|f(x, y)| \le y^2 + x^2 = r^2 \to 0 = f(0, 0)$.
- **(B) True:** For $y \neq 0$, $f_x = 2x\cos x - x^2\sin x \to 0 = f_x(x, 0)$.
- **(C) True:** $f_y(0, 0) = 0$, while for $y \neq 0$, $f_y = 2y\sin(1/y) - \cos(1/y)$ oscillates.
- **(D) FALSE (the answer!):** $\frac{|\Delta f - df|}{r} \le \frac{y^2 + x^2}{r} = r \to 0$, so $f$ **IS** differentiable at $(0, 0)$!""",
        "standard": r"""1. Read the question carefully: it asks which statement is **NOT** true.
2. **(A) Continuity at $(0, 0)$:** On $y = 0$, $f(x, 0) = 0$. On $y \neq 0$, $|f(x, y)| \le y^2 + x^2 = r^2 \to 0$. Thus $\lim_{(x,y)\to(0,0)} f = 0 = f(0, 0)$. (**A** is true.)
3. **(B) Continuity of $f_x$ at $(0, 0)$:**
   - For $y = 0$: $f(x, 0) = 0$ identically, so $f_x(x, 0) = 0$ (including $f_x(0, 0) = 0$).
   - For $y \neq 0$: $f_x(x, y) = 2x\cos x - x^2\sin x$, which tends to $0$ as $(x, y) \to (0, 0)$.
   Since both branches match $0$, $f_x$ IS continuous at $(0, 0)$. (**B** is true.)
4. **(C) Discontinuity of $f_y$ at $(0, 0)$:** At $(0, 0)$, $f_y(0, 0) = \lim_{k\to 0}\frac{k^2\sin(1/k)}{k} = 0$. For $y \neq 0$, $f_y(x, y) = 2y\sin(1/y) - \cos(1/y)$, which oscillates along $x = 0, y \to 0$. Thus $f_y$ is NOT continuous at $(0, 0)$. (**C** is true.)
5. **(D) Differentiability at $(0, 0)$:** With $f_x(0, 0) = f_y(0, 0) = 0$, $df = 0$. For $(h, k) \neq (0, 0)$:
   $$\frac{|\Delta f - df|}{\sqrt{h^2 + k^2}} \le \frac{k^2 + h^2}{\sqrt{h^2 + k^2}} = \sqrt{h^2 + k^2} \to 0.$$
   (On $k = 0$, the numerator is exact $0$!) Hence $f$ **IS** differentiable at $(0, 0)$, making **D** FALSE (the correct answer).""",
        "alt": [
            r"**Direct Squeeze on $f$:** $|f(x,y)| \le x^2 + y^2$ everywhere (even on $y = 0$!) immediately implies $f_x(0,0) = f_y(0,0) = 0$ AND $\frac{|f(h,k)|}{r} \le r \to 0$, proving differentiability in 2 lines!""",
        ],
        "mistake": r"""- **What goes wrong:** Using the false converse "$f_y$ is discontinuous $\implies f$ is not differentiable" (missing that **D** is false), or missing the word **NOT** true.
- **How to avoid it:** Whenever $f_x$ or $f_y$ is discontinuous, the $C^1$ theorem gives **no conclusion** — always check $\frac{\Delta f - df}{r} \to 0$ directly!""",
    },
    81: {
        "fast": r"""1. Away from $(0, 0)$: $f_x = \frac{x^2(x^2 + 3y^2)}{(x^2+y^2)^2}$ and $f_y = \frac{-2x^3 y}{(x^2+y^2)^2}$. At $(0, 0)$: $f_x = 1, f_y = 0$.
2. Both partials are globally bounded: $|f_x| \le 3$, $|f_y| \le 1$ (**A, B** true).
3. $\frac{\Delta f - df}{r} = -\frac{xy^2}{r^3} = -\cos\theta\sin^2\theta \not\to 0 \implies$ NOT diff. (**D** true).
4. **(C) is FALSE:** Along $y = 0$, $f_x(x, 0) = 1$, while along $x = 0$, $f_x(0, y) = 0$ ($1 \neq 0$, discontinuous!).""",
        "standard": r"""1. Read carefully: find the statement that is **FALSE**.
2. Compute partials at $(0, 0)$ by definition:
   - $f_x(0, 0) = \lim_{h\to 0}\frac{h^3/h^2}{h} = 1$.
   - $f_y(0, 0) = \lim_{k\to 0}\frac{0}{k} = 0$.
3. Compute partials for $(x, y) \neq (0, 0)$ by quotient rule:
   - $f_x(x, y) = \frac{3x^2(x^2 + y^2) - x^3(2x)}{(x^2 + y^2)^2} = \frac{x^2(x^2 + 3y^2)}{(x^2 + y^2)^2}$. Notice $0 \le f_x \le \frac{3x^2(x^2+y^2)}{(x^2+y^2)^2} \le 3$ (globally bounded! **A** true).
   - $f_y(x, y) = \frac{-2x^3 y}{(x^2 + y^2)^2}$. Since $|x| \le r$ and $|y| \le r$, $|f_y| \le \frac{2r^4}{r^4} = 2$ (tighter: $\le \frac{3\sqrt{3}}{8} < 1$, globally bounded! **B** true).
4. Test continuity of $f_x$ at $(0, 0)$:
   - Along $y = 0$ ($x \neq 0$): $f_x(x, 0) = \frac{x^4}{x^4} = 1$.
   - Along $x = 0$ ($y \neq 0$): $f_x(0, y) = \frac{0}{y^4} = 0$.
   Since $1 \neq 0$, $f_x$ is **NOT** continuous at $(0, 0)$. (**C** is FALSE.)
5. Test differentiability at $(0, 0)$: $df = 1\cdot h + 0\cdot k = h$, so:
   $$\frac{\Delta f - df}{\sqrt{h^2 + k^2}} = \frac{\frac{h^3}{h^2 + k^2} - h}{\sqrt{h^2 + k^2}} = \frac{-hk^2}{(h^2 + k^2)^{3/2}} = -\cos\theta\sin^2\theta.$$
   Depends on $\theta$, so $f$ is NOT differentiable at $(0, 0)$. (**D** is true.)""",
        "alt": [
            r"**Fast shortcut for (C):** Since $f$ is NOT differentiable at $(0,0)$ (homogeneous degree $1$) and $f_y$ is discontinuous too (along $y = x$, $f_y = -\frac{1}{2} \neq 0$), checking two axis paths for $f_x$ rules out (C) in 5 seconds.""",
        ],
        "mistake": r"""- **What goes wrong:** Assuming globally bounded partials imply continuity of partials or differentiability, or misreading **FALSE** as TRUE.
- **How to avoid it:** Always compare $f_x(x, 0)$ vs $f_x(0, y)$ — two different numbers prove discontinuity immediately.""",
    },
    82: {
        "fast": r"""1. On both axes, $f(h, 0) = f(0, k) = 0 \implies f_x(0, 0) = f_y(0, 0) = 0$, so $df = 0$.
2. Differentiability at $(0, 0)$ requires $\frac{|h|^p k}{(h^2 + k^2)^{3/2}} \to 0$.
3. In polar: $r^{p + 1 - 3}|\cos\theta|^p\sin\theta = r^{p - 2} K(\theta) \to 0 \iff p - 2 > 0 \iff p > 2$.
4. Infimum: $p_0 = \inf(2, \infty) = \mathbf{2}$.""",
        "standard": r"""1. Check partials at $(0, 0)$: since $p > 0$, $f(h, 0) = 0$ and $f(0, k) = 0$ for all $h, k$, giving $f_x(0, 0) = f_y(0, 0) = 0$ and $df = 0$.
2. Differentiability at $(0, 0)$ holds iff:
   $$\lim_{(h, k) \to (0, 0)} \frac{|h|^p k}{(h^2 + k^2)\sqrt{h^2 + k^2}} = 0.$$
3. Convert to polar ($h = r\cos\theta, k = r\sin\theta$):
   $$\frac{r^{p+1}|\cos\theta|^p\sin\theta}{r^3} = r^{p - 2}|\cos\theta|^p\sin\theta.$$
4. Since $|\cos\theta|^p|\sin\theta| \le 1$ and is non-zero (e.g., at $\theta = \frac{\pi}{4}$ it equals $2^{-(p+1)/2} > 0$):
   - **$p > 2$:** $|r^{p-2}K(\theta)| \le r^{p-2} \to 0$, so $f$ IS differentiable at $(0, 0)$.
   - **$p = 2$:** equals $\cos^2\theta\sin\theta$ (depends on $\theta$, not $0$), NOT differentiable.
   - **$p < 2$:** blows up along $\theta = \frac{\pi}{4}$, NOT differentiable.
5. Thus $p \in (2, \infty)$, whose infimum is $p_0 = 2$.""",
        "alt": [
            r"**Degree rule:** Continuity needs $(p + 1) - 2 > 0 \implies p > 1$; differentiability needs $(p + 1) - 2 > 1 \implies p > 2$.""",
        ],
        "mistake": r"""- **What goes wrong:** Answering $p_0 = 1$ (the threshold for **continuity**, forgetting the extra factor of $r = \sqrt{h^2+k^2}$ in the denominator for **differentiability**).
- **How to avoid it:** Always write $(h^2 + k^2)^{3/2}$ explicitly when testing differentiability of a fraction with denominator $h^2 + k^2$.""",
    },
    83: {
        "fast": r"""Recall the exact 2D implication diagram (Notes Pt 53):
- **(A) True:** $C^1$ in a neighborhood of $(a, b) \implies$ differentiable at $(a, b)$ (sufficient condition).
- **(B) True:** Differentiable at $(a, b) \implies$ continuous and both partials exist (necessary condition).
- **(C) False:** Converse fails (counterexample: $r^2\sin(1/r)$ or **Q80**).
- **(D) False:** Bounded partials + continuity still fail (counterexample: $\frac{x^3}{x^2+y^2}$ in **Q81**).
- Answer: **A, B**.""",
        "standard": r"""1. **(A):** This is the standard sufficient condition for differentiability in $\mathbb{R}^2$ (proved via LMVT on $f(a+h, b+k) - f(a+h, b) + f(a+h, b) - f(a, b)$ and continuity of $f_x, f_y$). (**A** is true.)
2. **(B):** If $f$ is differentiable at $(a, b)$, then $\Delta f = h f_x(a,b) + k f_y(a,b) + o(r)$, which immediately implies both partials exist and $\lim_{(h,k)\to(0,0)} \Delta f = 0$ (continuity). (**B** is true.)
3. **(C):** Counterexample: $f(x, y) = (x^2 + y^2)\sin\!\left(\frac{1}{\sqrt{x^2+y^2}}\right)$ ($f(0,0) = 0$) is differentiable at $(0, 0)$ (since $|f|/r \le r \to 0$), yet $f_x(x, 0) = 2x\sin(1/|x|) - \operatorname{sgn}(x)\cos(1/|x|)$ oscillates and is discontinuous at $(0, 0)$. (**C** is false.)
4. **(D):** Counterexample: $f(x, y) = \frac{x^3}{x^2 + y^2}$ ($f(0,0) = 0$) from **Q81** is continuous at $(0, 0)$ and has globally bounded partials ($|f_x| \le 3, |f_y| \le 1$) everywhere, yet is **NOT** differentiable at $(0, 0)$. (**D** is false.)""",
        "alt": [
            r"**Memory anchor:** Memorize the one-way ladder: `C¹ (conts. partials)  ⇒  diff.  ⇒  conts. + partials exist`. Every reverse arrow is false, and `bounded partials` sits strictly outside the ladder.""",
        ],
        "mistake": r"""- **What goes wrong:** Picking **C** (treating $C^1 \iff$ diff.) or **D** (confusing *bounded* partials with *continuous* partials).
- **How to avoid it:** Always recall the two killer counterexamples: $r^2\sin(1/r)$ (kills C) and $\frac{x^3}{x^2+y^2}$ (kills D).""",
    },
}
