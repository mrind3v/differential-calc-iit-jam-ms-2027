# Expanded multiline solutions for Q29–Q58 (Modules C & D).

PROBLEMS = {
    29: {
        "fast": r"""Inspect each absolute-value term separately:
- $(x - 2)|x^2 - 4| = (x - 2)|x - 2|\cdot |x + 2|$: smoothed at $x = 2$ (diff.), corner at $x = -2$ (**not diff.**).
- $|x + 3|$: sharp corner at $x = -3$ (**not diff.**).
- $x|x|$: smoothed at $x = 0$ (derivative $0$, **diff.**).
- Non-differentiable set: $\{-3, -2\}$ (Option **C**).""",
        "standard": r"""1. Check $t_1(x) = x|x|$ at $x = 0$: for $h \neq 0$, $\frac{t_1(h) - 0}{h} = |h| \to 0$, so $t_1'(0) = 0$ exists (and $t_1$ is differentiable everywhere on $\mathbb{R}$).
2. Check $t_2(x) = |x + 3|$: differentiable everywhere except at $x = -3$, where $\text{LHD} = -1 \neq +1 = \text{RHD}$.
3. Factor $t_3(x) = (x - 2)|x^2 - 4| = (x - 2)|x - 2|\cdot |x + 2|$:
   - At $x = 2$: $\frac{t_3(2+h) - 0}{h} = |h|\cdot |4 + h| \to 0$, so $t_3'(2) = 0$ exists!
   - At $x = -2$: $\text{LHD} = (-4)|-4|(-1) = -16$? Check sign: for $x < -2$, $x^2 - 4 > 0$, so $t_3(x) = (x-2)(x^2-4)$ gives $t_3'(-2^-) = (-4)(-4) = +16$. For $x > -2$, $t_3(x) = -(x-2)(x^2-4)$ gives $t_3'(-2^+) = -16$. Since $16 \neq -16$, $t_3$ is NOT differentiable at $x = -2$.
4. At any point where two terms are differentiable and one is not, the sum is **not** differentiable (otherwise subtracting the two smooth terms would make the third differentiable).
5. Therefore $f$ fails to be differentiable **only** at $\{-3, -2\}$.""",
        "alt": [
            r"**General smoothing rule:** $g(x)|x - a|$ (with $g$ continuous at $a$) is differentiable at $a$ **if and only if** $g(a) = 0$. Checking $g(2)=0$, $g(-2)=-4\cdot 4\neq 0$, $g(0)=0$, $g(-3)=1\neq 0$ solves this in 10 seconds!",
        ],
        "mistake": r"""- **What goes wrong:** Marking every zero inside $|\cdot|$ (giving $\{-3, -2, 0, 2\}$ or $\{-3, -2, 2\}$) without checking for smoothing factors $(x-2)$ or $x$.
- **How to avoid it:** Apply the rule: $g(x)|x - a|$ is differentiable at $a \iff g(a) = 0$.""",
    },
    30: {
        "fast": r"""1. Differentiability of a $\mathbb{Q}/\mathbb{Q}^c$ split at $x = 2$ requires matching **both** value and derivative of $g(x)=x^3+2x$ and $h(x)=ax+b$ at $x = 2$.
2. Match derivatives: $g'(2) = 3(4) + 2 = 14 \implies a = 14$.
3. Match values: $g(2) = 8 + 4 = 12 \implies 14(2) + b = 12 \implies b = -16$.
4. Answer: $a - b = 14 - (-16) = \mathbf{30}$.""",
        "standard": r"""1. **Continuity at $x = 2$ (necessary for differentiability):** By Notes Pt 18, $f$ is continuous at $x = 2$ iff $g(2) = h(2)$, i.e.:
   $$2^3 + 2(2) = 2a + b \implies 2a + b = 12.$$
2. **Differentiability at $x = 2$:** Take a sequence of rationals $r_n \to 2$ and a sequence of irrationals $s_n \to 2$ ($r_n, s_n \neq 2$).
   - Along rationals: $\frac{f(r_n) - f(2)}{r_n - 2} = \frac{g(r_n) - g(2)}{r_n - 2} \to g'(2) = 3(2)^2 + 2 = 14$.
   - Along irrationals: $\frac{f(s_n) - f(2)}{s_n - 2} = \frac{h(s_n) - h(2)}{s_n - 2} = a$.
3. For $f'(2)$ to exist, both limits must agree, so $a = 14$.
4. Plug $a = 14$ into $2a + b = 12$: $28 + b = 12 \implies b = -16$.
5. (Sufficiency: for any $x \neq 2$, the difference quotient lies between $\frac{g(x)-g(2)}{x-2} \to 14$ and $a = 14$, so by Squeeze $f'(2) = 14$.)
6. Compute $a - b = 14 - (-16) = 30$.""",
        "alt": [
            r"**Tangent-line interpretation:** $y = ax + b$ must literally be the **tangent line** to $y = x^3 + 2x$ at $(2, 12)$: $y - 12 = 14(x - 2) \implies y = 14x - 16$.",
        ],
        "mistake": r"""- **What goes wrong:** Matching only continuity ($2a + b = 12$) without matching slopes, or dropping the double negative in $14 - (-16)$ (getting $-2$).
- **How to avoid it:** Think "tangent line" immediately for any $\mathbb{Q}/\mathbb{Q}^c$ differentiability problem.""",
    },
    31: {
        "fast": r"""1. Continuity at $0$: LHL $= 3a - 6$, RHL $= 0$, $f(0) = 0 \implies a = 2$.
2. LHD (with $a=2$): $\lim_{x\to 0^-}\frac{2(\sin 3x - 3x)}{x^2} = 0$.
3. RHD: $\lim_{x\to 0^+}\left(b + \frac{e^x - 1 - x}{x^2}\right) = b + \frac{1}{2}$.
4. Set LHD = RHD: $b = -\frac{1}{2} \implies a + 2b = 2 + 2(-\frac{1}{2}) = \mathbf{1}$ (Option **A**).""",
        "standard": r"""1. **Step 1 — Continuity at $x = 0$:** Differentiability implies continuity, so LHL = RHL = $f(0) = 0$.
   - $\text{LHL} = \lim_{x\to 0^-}\left(a\frac{\sin 3x}{x} - 6\right) = 3a - 6$.
   - $\text{RHL} = \lim_{x\to 0^+}\left(bx + \frac{e^x - 1}{x} - 1\right) = 0 + 1 - 1 = 0$.
   Equating $3a - 6 = 0$ gives $a = 2$.
2. **Step 2 — Left-hand derivative at $x = 0$:** With $a = 2$ and $f(0) = 0$:
   $$\text{LHD} = \lim_{x\to 0^-}\frac{f(x) - 0}{x} = \lim_{x\to 0^-}\frac{2\sin(3x) - 6x}{x^2}.$$
   Expand $\sin(3x) = 3x - \frac{27x^3}{6} + O(x^5)$: numerator is $-9x^3 + O(x^5)$, so $\frac{-9x^3 + O(x^5)}{x^2} = -9x + O(x^3) \to 0$.
3. **Step 3 — Right-hand derivative at $x = 0$:**
   $$\text{RHD} = \lim_{x\to 0^+}\frac{f(x) - 0}{x} = \lim_{x\to 0^+}\left(b + \frac{e^x - 1 - x}{x^2}\right).$$
   Expand $e^x - 1 - x = \frac{x^2}{2} + O(x^3)$, so $\text{RHD} = b + \frac{1}{2}$.
4. **Step 4 — Equate LHD and RHD:** $b + \frac{1}{2} = 0 \implies b = -\frac{1}{2}$.
5. Compute $a + 2b = 2 + 2\!\left(-\frac{1}{2}\right) = 2 - 1 = 1$.""",
        "alt": [
            r"**L'Hospital for LHD/RHD:** Apply L'Hospital to $\frac{2\sin(3x)-6x}{x^2}$ ($\to \frac{6\cos 3x - 6}{2x} \to 0$) and $\frac{e^x - 1 - x}{x^2}$ ($\to \frac{e^x - 1}{2x} \to \frac{1}{2}$).",
        ],
        "mistake": r"""- **What goes wrong:** Confusing $\frac{\sin 3x - 3x}{x^2}$ with $\frac{\sin 3x - 3x}{x^3}$ (getting a non-zero LHD), or skipping Step 1 (continuity).
- **How to avoid it:** Always write out the power of $x$ in the denominator of $\frac{f(x) - f(0)}{x}$ explicitly — dividing by $x$ raises $x$ to $x^2$!""",
    },
    32: {
        "fast": r"""- **(A) True:** $\frac{f_1(x)}{x} = \sin^2(1/x) \in [0, 1]$ oscillates $\implies$ NOT diff. at $0$.
- **(B) True:** $\left|\frac{f_2(x)}{x}\right| = |\sin x \sin(1/x)| \le |\sin x| \to 0 \implies f_2'(0) = 0$.
- **(C) True:** $f_3'(x) = \frac{3}{2}|x|^{1/2}$ exists everywhere, but $f_3''(0)$ DNE ($\infty$).
- **(D) False:** $f_4'(x) = 2x\sin(1/x) - \cos(1/x)$ oscillates at $0$, so $f_4'$ is NOT continuous at $0$.
- Answer: **A, B, C**.""",
        "standard": r"""1. **(A) $f_1(x) = x\sin^2(1/x)$:** Difference quotient at $0$ is $\frac{f_1(x)-0}{x} = \sin^2(1/x)$. Take $x_n = \frac{1}{n\pi} \to 0$ (gives $0$) and $y_n = \frac{1}{n\pi + \pi/2} \to 0$ (gives $1$). Since $0 \neq 1$, $f_1'(0)$ DNE. (**A** is true.)
2. **(B) $f_2(x) = x(\sin x)\sin(1/x)$:** Difference quotient is $\sin x \sin(1/x)$. Since $|\sin(1/x)| \le 1$, $|\sin x\sin(1/x)| \le |\sin x| \to 0$ as $x \to 0$. Thus $f_2'(0) = 0$. (**B** is true.)
3. **(C) $f_3(x) = x|x|^{1/2}$:** For $x > 0$, $f_3(x) = x^{3/2} \implies f_3'(x) = \frac{3}{2}x^{1/2}$; for $x < 0$, $f_3(x) = -(-x)^{3/2} \implies f_3'(x) = \frac{3}{2}(-x)^{1/2}$. At $x = 0$, $\frac{f_3(h)}{h} = |h|^{1/2} \to 0$, so $f_3'(0) = 0$. Thus $f_3'(x) = \frac{3}{2}|x|^{1/2}$ exists on all of $\mathbb{R}$. However, $\frac{f_3'(h) - 0}{h} = \frac{3}{2}\frac{|h|^{1/2}}{h} = \pm\frac{3}{2|h|^{1/2}} \to \pm\infty$, so $f_3''(0)$ DNE. (**C** is true.)
4. **(D) $f_4(x) = x^2\sin(1/x)$:** $f_4'(0) = \lim_{h\to 0} h\sin(1/h) = 0$, so it is differentiable at $0$. For $x \neq 0$, $f_4'(x) = 2x\sin(1/x) - \cos(1/x)$, which has no limit as $x \to 0$ due to $\cos(1/x)$. Hence $f_4'$ is NOT continuous at $0$. (**D** is false.)""",
        "alt": [
            r"**Effective-power rule for $x^p\sin(1/x)$:** At $x = 0$, $f$ is continuous for $p > 0$, $f'$ exists for $p > 1$, and $f'$ is continuous for $p > 2$. Notice $f_2 \sim x^2\sin(1/x)$ has $p = 2 > 1$!",
        ],
        "mistake": r"""- **What goes wrong:** Thinking $\sin^2(1/x) \ge 0$ forces a limit in (A), or confusing "differentiable at $0$" with "$f'$ continuous at $0$" in (D).
- **How to avoid it:** Always memorize the classic $f_4(x) = x^2\sin(1/x)$ as the #1 counterexample to $D^1 \implies C^1$.""",
    },
    33: {
        "fast": r"""- **(A) True:** $g(1^-) = 2(1) = 2 = 1^2 + 1 = g(1^+)$ $\implies g$ continuous at $1 \implies G'(1) = g(1) = 2$.
- **(B) False:** $g(2^-) = 5 \neq 7 = g(2^+)$ (jump discontinuity) $\implies G$ has a corner at $2$ (not diff.).
- **(C) False:** Twice differentiable ($D^2$) does NOT imply $h''$ is continuous ($C^2$).
- **(D) True:** $h'$ is differentiable $\implies h'$ is continuous $\implies$ bounded on compact $[-5, 5]$ by EVT.
- Answer: **A, D**.""",
        "standard": r"""1. **Analyze $G(x) = \int_0^x g(t)\,dt$ at $x = 1$:**
   - Left limit of $g$: $\lim_{t\to 1^-} 2t = 2$.
   - Right limit of $g$: $\lim_{t\to 1^+}(t^2 + 1) = 2$, matching $g(1) = 2$.
   Since $g$ is continuous at $x = 1$, the Fundamental Theorem of Calculus gives $G'(1) = g(1) = 2$. (**A** is true.)
2. **Analyze $G(x)$ at $x = 2$:**
   - $\text{LHD of } G$ at $2$: $\lim_{t\to 2^-}(t^2 + 1) = 5$.
   - $\text{RHD of } G$ at $2$: $\lim_{t\to 2^+}(t^2 + 3) = 7$.
   Since $5 \neq 7$, $G$ is NOT differentiable at $x = 2$. (**B** is false.)
3. **Analyze twice-differentiable $h$:**
   - **(C):** Take $h(x) = x^3\sin(1/x)$ (with $h(0) = 0$) — wait, check $h''$: $h(x) = \int_0^x t^2\sin(1/t)\,dt$ (or $h(x) = x^3\sin(1/x)$? Better: any antiderivative of $x^2\sin(1/x)$ has $h'$ differentiable everywhere with $h''$ discontinuous at $0$!). So $h''$ need not be continuous. (**C** is false.)
   - **(D):** Because $h''$ exists everywhere, $h'$ is differentiable everywhere, hence **continuous** everywhere. By EVT, a continuous function on the closed bounded interval $[-5, 5]$ is bounded. (**D** is true.)""",
        "alt": [
            r"**Direct integration check on $G$:** Integrate $g$ piecewise to get $G(x) = x^2$ ($[0,1)$), $\frac{x^3}{3} + x - \frac{1}{3}$ ($[1,2)$), and $\frac{x^3}{3} + 3x - \frac{13}{3}$ ($[2,3]$), then compare left/right slopes at $1$ and $2$ directly.",
        ],
        "mistake": r"""- **What goes wrong:** Assuming every formula switch in piecewise $g$ breaks $G'$, or conflating "$h$ is twice differentiable" with "$h''$ is continuous" (and vice versa, forgetting $h'$ IS continuous).
- **How to avoid it:** Always map the exact chain: $h''\text{ exists} \implies h'\text{ diff.} \implies h'\text{ conts.} \implies h'\text{ bounded on }[a,b]$.""",
    },
    34: {
        "fast": r"""1. $h(x) = x(x - 3)g(x)$ vanishes at $0$, $3$, and the $4$ distinct roots of $g$ in $(0, 3)$.
2. Total distinct zeros of $h$ in $[0, 3]$: $4 + 2 = 6$.
3. Iterated Rolle (Notes Pt 24): $h' \ge 5$, $h'' \ge 4$, $h''' \ge 6 - 3 = \mathbf{3}$ distinct roots in $(0, 3)$.""",
        "standard": r"""1. Let the $4$ distinct roots of $g$ in $(0, 3)$ be $0 < r_1 < r_2 < r_3 < r_4 < 3$.
2. Because $h(x) = x(x - 3)g(x)$, we also have $h(0) = 0$ and $h(3) = 0$. So $h$ has **6** distinct ordered zeros in $[0, 3]$:
   $$0 < r_1 < r_2 < r_3 < r_4 < 3.$$
3. Apply Rolle's theorem to $h$ on each of the $5$ adjacent open subintervals $(0, r_1), (r_1, r_2), (r_2, r_3), (r_3, r_4), (r_4, 3)$: $h'$ has at least $5$ distinct zeros in $(0, 3)$.
4. Apply Rolle's theorem to $h'$ between its $5$ zeros: $h''$ has at least $4$ distinct zeros in $(0, 3)$.
5. Apply Rolle's theorem to $h''$ between its $4$ zeros: $h'''$ has at least $3$ distinct zeros in $(0, 3)$.
6. Attainability check: if $g$ is the degree-$4$ polynomial with roots $r_1, r_2, r_3, r_4$, then $h$ has degree $6$ and $h'''$ has degree $3$, so $h'''$ has **exactly** $3$ roots. Thus minimum $m = 3$.""",
        "alt": [
            r"**General formula:** If $h$ has $n$ distinct real roots in $[a, b]$ and is $k$-times differentiable, then $h^{(k)}$ has at least $n - k$ distinct real roots in $(a, b)$.",
        ],
        "mistake": r"""- **What goes wrong:** Forgetting the two endpoint roots $x = 0$ and $x = 3$ supplied by $x(x - 3)$, which gives $4 - 3 = 1$ instead of $6 - 3 = 3$.
- **How to avoid it:** Always list the full sorted zero sequence including roots of the multiplier factor $f(x)$.""",
    },
    35: {
        "fast": r"""1. Roots satisfy $\cos x = -\frac{x}{2\pi}$, so all roots lie in $[-2\pi, 2\pi]$.
2. Notice $x = -2\pi$ is an **exact** root with $f'(-2\pi) = 1 > 0$.
3. Trace signs at key points: $f(-2\pi) = 0$ (rises then dips since $f(-\frac{3\pi}{2}) = -\frac{3\pi}{2} < 0$ $\implies$ **2 roots** on $[-2\pi, -\frac{3\pi}{2}]$).
4. Remaining signs: $f(-\frac{\pi}{2}) < 0$, $f(0) > 0$, $f(\frac{\pi}{2}) > 0$, $f(\pi) < 0$, $f(\frac{3\pi}{2}) > 0$, $f(2\pi) > 0$ $\implies$ **3 more roots**.
5. Total $= 2 + 3 = \mathbf{5}$ (Option **D**).""",
        "standard": r"""1. Since $|\cos x| \le 1$, any solution to $x = -2\pi\cos x$ satisfies $|x| \le 2\pi$.
2. Compute $f'(x) = 1 - 2\pi\sin x$. Critical points satisfy $\sin x = \frac{1}{2\pi} \approx 0.159$. Let $\alpha = \arcsin\!\left(\frac{1}{2\pi}\right) \in (0, 0.2)$.
3. On $[-2\pi, 2\pi]$, the critical points are:
   - $x_1 = -2\pi + \alpha$ (local max): since $f(-2\pi) = 0$ and $f'(-2\pi) = 1 > 0$, we strictly have $f(x_1) > 0$.
   - $x_2 = -\pi - \alpha$ (local min): $f(x_2) < f(-\frac{3\pi}{2}) = -\frac{3\pi}{2} < 0$.
   - $x_3 = \alpha$ (local max): $f(x_3) > f(0) = 2\pi > 0$.
   - $x_4 = \pi - \alpha$ (local min): $f(x_4) < f(\pi) = -\pi < 0$.
4. Count roots across the 5 strictly monotonic intervals (IVT + monotonicity):
   - At left boundary: $x = -2\pi$ is **root #1** ($f(-2\pi) = 0$).
   - On $(x_1, x_2)$: $f(x_1) > 0$ to $f(x_2) < 0 \implies$ **root #2** (near $-5.96$).
   - On $(x_2, x_3)$: $f(x_2) < 0$ to $f(x_3) > 0 \implies$ **root #3** (near $-1.35$).
   - On $(x_3, x_4)$: $f(x_3) > 0$ to $f(x_4) < 0 \implies$ **root #4** (near $1.87$).
   - On $(x_4, 2\pi]$: $f(x_4) < 0$ to $f(2\pi) = 4\pi > 0 \implies$ **root #5** (near $4.02$).
5. Total exact number of real roots $= 5$.""",
        "alt": [
            r"**Graph intersection:** Sketch $y = \cos x$ and the line $y = -x/(2\pi)$ from $(-2\pi, 1)$ to $(2\pi, -1)$. The line hits the left peak $(-2\pi, 1)$ with slope $-\frac{1}{2\pi} < 0$ (below the flat tangent!), immediately cutting through the cosine wave again just to its right — 5 intersections total!",
        ],
        "mistake": r"""- **What goes wrong:** Missing root #2 just right of the exact boundary root $x = -2\pi$ (counting $3$ or $4$ instead of $5$).
- **How to avoid it:** Whenever a curve hits $y = 0$ at an endpoint of $[-A, A]$ with a **nonzero slope**, check the adjacent local extremum immediately — it forces a second crossing nearby!""",
    },
    36: {
        "fast": r"""1. Recognize the integrating factor: $p'(x) + \frac{1}{3}p(x) = 0 \iff \frac{d}{dx}\bigl(e^{x/3}p(x)\bigr) = 0$.
2. Let $H(x) = e^{x/3}(x - 1)(x - 2)(x - 4)$: it vanishes at $1, 2, 4$, so Rolle gives $\ge 1$ root in $(1, 2)$ and $\ge 1$ root in $(2, 4)$.
3. As $x \to -\infty$, $H(x) \to 0$ (exponential beats cubic), and $H(1) = 0$, giving a **3rd root** in $(-\infty, 1)$.
4. Since the equation is a **cubic** (at most 3 real roots), there is **exactly 1** root in $(1,2)$ and **exactly 1** in $(2,4)$ (Option **B**).""",
        "standard": r"""1. Compute $p'(x) = \frac{d}{dx}(x^3 - 7x^2 + 14x - 8) = 3x^2 - 14x + 14$.
2. Notice the given equation is literally $p'(x) + \frac{1}{3}p(x) = 0$. Multiply by $e^{x/3} > 0$:
   $$\frac{d}{dx}\bigl[e^{x/3}p(x)\bigr] = e^{x/3}\left(p'(x) + \frac{1}{3}p(x)\right) = 0.$$
3. Let $H(x) = e^{x/3}p(x) = e^{x/3}(x-1)(x-2)(x-4)$. Then $H(1) = H(2) = H(4) = 0$.
4. Apply Rolle's theorem on $[1, 2]$ and $[2, 4]$: $H'(x) = 0$ has **at least one** root in $(1, 2)$ and **at least one** root in $(2, 4)$.
5. Locate the 3rd root outside $(1, 4)$: for $x < 1$, all three linear factors are negative, so $H(x) < 0$. Moreover $\lim_{x\to -\infty} H(x) = 0$ (since $e^{x/3} \to 0$ faster than $|x|^3$). Because $H(1) = 0$ and $H$ is continuous and negative on $(-\infty, 1)$, $H$ attains a negative global minimum at some $c_0 \in (-\infty, 1)$ where $H'(c_0) = 0$.
6. Since $p'(x) + \frac{1}{3}p(x)$ is a polynomial of **degree 3**, it has at most $3$ real roots. Therefore we have **exact** counts: $1$ in $(-\infty, 1)$, $1$ in $(1, 2)$, and $1$ in $(2, 4)$. (**B** is true.)""",
        "alt": [
            r"**Direct sign check on $q(x) = 3p'(x) + p(x)$:** Evaluate $q(1) = 3p'(1) = 9 > 0$, $q(2) = 3p'(2) = -6 < 0$, $q(4) = 3p'(4) = 18 > 0$, and $q(-\infty) = -\infty$ — IVT puts one root in each of $(-\infty, 1), (1, 2), (2, 4)$!",
        ],
        "mistake": r"""- **What goes wrong:** Claiming Rolle gives "all three roots in $(1, 4)$" (Option **D**), or failing to locate the third root in $(-\infty, 1)$ to rule out a second root in $(1, 2)$ or $(2, 4)$.
- **How to avoid it:** Whenever an equation is $p'(x) + kp(x) = 0$, check the sign of $p'(x)$ at the roots of $p$ — IVT + degree count is bulletproof!""",
    },
    37: {
        "fast": r"""1. Differentiate: $f'(x) = x^2(4x + 3b) = 0 \implies$ unique global minimum at $x = -\frac{3b}{4}$ (since $f(\pm\infty) = +\infty$).
2. No real root $\iff f\!\left(-\frac{3b}{4}\right) > 0$:
   $$16 - \frac{27b^4}{256} > 0 \iff b^4 < \frac{4096}{27}.$$
3. Take 4th root: $k = \dfrac{8}{3^{3/4}} \approx \mathbf{3.51}$.""",
        "standard": r"""1. Since $f(x) = x^4 + bx^3 + 16$ is an even-degree polynomial with positive leading coefficient, $\lim_{x\to\pm\infty} f(x) = +\infty$, so $f$ attains a global minimum on $\mathbb{R}$.
2. Compute $f'(x) = 4x^3 + 3bx^2 = x^2(4x + 3b)$. Critical points are $x = 0$ (inflection, since $x^2 \ge 0$ does not change sign) and $x = -\frac{3b}{4}$ (where $f'$ changes $- \to +$, giving the global minimum).
3. Evaluate the global minimum value:
   $$f\!\left(-\frac{3b}{4}\right) = \left(-\frac{3b}{4}\right)^4 + b\left(-\frac{3b}{4}\right)^3 + 16 = \frac{81b^4}{256} - \frac{108b^4}{256} + 16 = 16 - \frac{27b^4}{256}.$$
4. $f(x) = 0$ has no real root iff this global minimum is strictly positive:
   $$16 - \frac{27b^4}{256} > 0 \iff b^4 < \frac{16 \times 256}{27} = \frac{4096}{27} = \frac{8^4}{3^3}.$$
5. Since $b > 0$, this holds iff $0 < b < \frac{8}{3^{3/4}}$.
6. Therefore $k = \frac{8}{3^{3/4}} \approx 3.5095 \approx 3.51$.""",
        "alt": [
            r"**AM-GM on $x < 0$:** Write $t = -x > 0$ so $t^4 + 16 = bt^3 \implies b = t + \frac{16}{t^3}$. Split as $\frac{t}{3} + \frac{t}{3} + \frac{t}{3} + \frac{16}{t^3} \ge 4\left(\frac{16}{27}\right)^{1/4} = \frac{8}{3^{3/4}}$!",
        ],
        "mistake": r"""- **What goes wrong:** Assuming $b > 0$ makes $f(x) > 0$ everywhere (forgetting $x < 0$ makes $bx^3 < 0$), or forgetting the $4$-th root when computing $k$.
- **How to avoid it:** Note that $16 = 2^4$ and $256 = 4^4$, so $(16\cdot 256)^{1/4} = 2\cdot 4 = 8$ cleanly without calculator errors!""",
    },
    38: {
        "fast": r"""- **(A) True:** Continuity forces $f(2) = 5$; repeated Rolle on $[2 + \frac{1}{n+1}, 2 + \frac{1}{n}]$ plus continuity of $f', f''$ forces $f'(2) = f''(2) = 0$.
- **(B) False:** $|x - 1|$ is NOT differentiable at $x = 1 \in (0, 2)$.
- **(C) True:** $f(0) = f(4) = 7$, and quadratic midpoint shortcut gives unique $c = \frac{0+4}{2} = 2$.
- **(D) True:** Reverse Rolle: $m = 3$ zeros of $f'$ implies at most $m + 1 = 4$ zeros of $f$.
- Answer: **A, C, D**.""",
        "standard": r"""1. **(A):** Since $f$ is thrice differentiable, $f, f', f''$ are all **continuous** on $\mathbb{R}$. Letting $n\to\infty$ in $f(2 + 1/n) = 5$ gives $f(2) = 5$. Applying Rolle on $[2 + \frac{1}{n+1}, 2 + \frac{1}{n}]$ yields $c_n \in (2 + \frac{1}{n+1}, 2 + \frac{1}{n})$ with $f'(c_n) = 0$. Since $c_n \to 2$, continuity of $f'$ gives $f'(2) = 0$. Applying Rolle again to $f'$ on $[c_{n+1}, c_n]$ yields $d_n \to 2$ with $f''(d_n) = 0$, so continuity of $f''$ gives $f''(2) = 0$. (**A** is true.)
2. **(B):** Rolle's theorem requires differentiability on the entire open interval $(0, 2)$. Because $|x - 1|$ has a sharp corner at $x = 1$, Rolle is **not** applicable. (**B** is false.)
3. **(C):** $f(x) = 3x^2 - 12x + 7$ is a polynomial (continuous & diff. everywhere) with $f(0) = 7 = f(4)$. Setting $f'(c) = 6c - 12 = 0$ gives the unique solution $c = 2 \in (0, 4)$. (**C** is true.)
4. **(D):** If $f$ had $5$ or more distinct real roots, Rolle's theorem would guarantee at least $4$ distinct real roots of $f'$, contradicting that $f'$ has only $3$. Thus $f$ has at most $4$ distinct real roots. (**D** is true.)""",
        "alt": [
            r"**For (A), Taylor check:** Non-constant functions like $f(x) = 5 + (x-2)^4\sin\!\left(\frac{\pi}{x-2}\right)$ (Wait: that's $C^1$ but not $D^3$ — use $(x-2)^7\sin(\pi/(x-2))$) satisfy the hypothesis while remaining non-constant!",
        ],
        "mistake": r"""- **What goes wrong:** Skipping the differentiability check in (B) just because $f(0) = f(2)$, or being tricked by the word "non-constant" in (A).
- **How to avoid it:** Always check Rolle's 3 hypotheses in strict order: continuity on $[a,b]$ $\to$ differentiability on $(a,b)$ $\to$ $f(a) = f(b)$.""",
    },
    39: {
        "fast": r"""1. LMVT on $[0, 2]$: $\frac{7 - 1}{2 - 0} = 3 \implies \exists c_1 \in (0, 2)$ with $f'(c_1) = 3$ (**A** true).
2. LMVT on $[5, 7]$: $\frac{13 - 7}{7 - 5} = 3 \implies \exists c_2 \in (5, 7)$ with $f'(c_2) = 3$ (**B** true).
3. Rolle on $f'$ over $[c_1, c_2]$: $\exists c_3 \in (c_1, c_2) \subset (0, 7)$ with $f''(c_3) = 0$ (**C** true; **D** false!).
4. Answer: **A, B, C**.""",
        "standard": r"""1. Since $f$ is twice differentiable on $\mathbb{R}$, both $f$ and $f'$ are continuous and differentiable on every closed interval.
2. Apply LMVT to $f$ on $[0, 2]$:
   $$\exists c_1 \in (0, 2) \quad \text{such that} \quad f'(c_1) = \frac{f(2) - f(0)}{2 - 0} = \frac{7 - 1}{2} = 3. \quad (\textbf{A}\text{ true})$$
3. Apply LMVT to $f$ on $[5, 7]$:
   $$\exists c_2 \in (5, 7) \quad \text{such that} \quad f'(c_2) = \frac{f(7) - f(5)}{7 - 5} = \frac{13 - 7}{2} = 3. \quad (\textbf{B}\text{ true})$$
4. Notice $c_1 < 2 < 5 < c_2$, so $c_1 \neq c_2$, and $f'(c_1) = f'(c_2) = 3$.
5. Apply Rolle's theorem to $f'$ on $[c_1, c_2]$: there exists $c_3 \in (c_1, c_2) \subset (0, 7)$ such that $f''(c_3) = 0$. (**C** is true, which immediately disproves **D**.)""",
        "alt": [
            r"**Use $[2, 5]$ too:** LMVT on $[2, 5]$ gives $f'(c_0) = 0$ — showing $f'$ goes $3 \to 0 \to 3$, so $f''$ actually changes sign (negative somewhere in $(c_1, c_0)$ and positive somewhere in $(c_0, c_2)$)!",
        ],
        "mistake": r"""- **What goes wrong:** Only looking for equal values of $f$ (such as $f(2) = f(5) = 7$) and missing that **equal secant slopes** let you apply Rolle to $f'$.
- **How to avoid it:** Always compute the average slope $\frac{\Delta y}{\Delta x}$ on every consecutive subinterval given in the prompt.""",
    },
    40: {
        "fast": r"""1. Apply LMVT to $f$ on $[n, n+1]$: $\exists c_n \in (n, n+1)$ with $f'(c_n) = f(n+1) - f(n) \to 4 - 4 = 0$.
2. Hence $|f'(c_n)| \to 0$ as $c_n \to \infty$, forcing $\liminf_{x\to\infty} |f'(x)| = 0$ (**D** true).
3. Counterexample for (A), (B), (C): $f(x) = 4 + \frac{\sin(x^3)}{x+2} > 0$ is $C^1$ with $f(x) \to 4$, yet $\limsup f' = +\infty$ and $\liminf f' = -\infty$.
4. Answer: **D** only.""",
        "standard": r"""1. **Prove (D):** For each positive integer $n$, $f$ is continuous on $[n, n+1]$ and differentiable on $(n, n+1)$. By LMVT, $\exists c_n \in (n, n+1)$ such that:
   $$f'(c_n) = \frac{f(n+1) - f(n)}{(n+1) - n} = f(n+1) - f(n).$$
   Since $\lim_{x\to\infty} f(x) = 4$, we have $f(n+1) - f(n) \to 4 - 4 = 0$. Therefore $|f'(c_n)| \to 0$ along a sequence $c_n \to \infty$. Because $|f'(x)| \ge 0$ everywhere, this forces $\liminf_{x\to\infty} |f'(x)| = 0$. (**D** is true.)
2. **Disprove (A), (B), (C) with one counterexample:** Set
   $$f(x) = 4 + \frac{\sin(x^3)}{x + 2} \qquad (x > 0).$$
   - Positivity: $\left|\frac{\sin(x^3)}{x+2}\right| < \frac{1}{2}$, so $f(x) > 3.5 > 0$ for all $x > 0$.
   - Smoothness: clearly $C^1$ on $(0, \infty)$.
   - Limit: $|f(x) - 4| \le \frac{1}{x+2} \to 0 \implies \lim_{x\to\infty} f(x) = 4$.
   - Derivative: $f'(x) = \frac{3x^2\cos(x^3)}{x+2} - \frac{\sin(x^3)}{(x+2)^2}$. Choosing $x_n = (2n\pi)^{1/3} \to \infty$ gives $f'(x_n) = \frac{3x_n^2}{x_n+2} \to +\infty$ ($\limsup f' = +\infty$); choosing $y_n = ((2n+1)\pi)^{1/3} \to \infty$ gives $f'(y_n) \to -\infty$ ($\liminf f' = -\infty$).
   Thus (A), (B), and (C) are all false!""",
        "alt": [
            r"**Intuition check:** A curve approaching a horizontal asymptote $y = 4$ can wiggle faster and faster with shrinking amplitude, creating arbitrarily steep positive AND negative slopes while still having flat peaks ($f' = 0$)!""",
        ],
        "mistake": r"""- **What goes wrong:** Assuming $\lim_{x\to\infty} f(x) = L$ implies $\lim f'(x) = 0$, or confusing $\liminf f'(x) = 0$ (**C**) with $\liminf |f'(x)| = 0$ (**D**).
- **How to avoid it:** Always remember this MSQ can have **only 1 correct option** — test the fast-oscillating decaying function $L + \frac{\sin(x^3)}{x+2}$ immediately.""",
    },
    41: {
        "fast": r"""1. Spot the chain-rule derivative of $h(x) = e^{f(x)} + f(x)$: $h'(x) = (e^{f(x)} + 1)f'(x)$.
2. Evaluate endpoints: $h(0) = e^0 + 0 = 1$, and $h(1) = e + 1$ (given!).
3. Apply LMVT to $h$ on $[0, 1]$: $(e^{f(c)} + 1)f'(c) = \frac{(e+1) - 1}{1 - 0} = e$.
4. Divide by $e^{f(c)} + 1 > 0$: $f'(c) = \dfrac{e}{e^{f(c)} + 1}$ (Option **A**).""",
        "standard": r"""1. Define the auxiliary function $h : [0, 1] \to \mathbb{R}$ by $h(x) = e^{f(x)} + f(x)$.
2. Because $f$ is continuous on $[0, 1]$ and differentiable on $(0, 1)$, so is $h$.
3. Compute $h$ at the endpoints using the given conditions:
   - $h(0) = e^{f(0)} + f(0) = e^0 + 0 = 1$.
   - $h(1) = e^{f(1)} + f(1) = e + 1$.
4. Apply Lagrange's Mean Value Theorem to $h$ on $[0, 1]$: there exists $c \in (0, 1)$ such that:
   $$h'(c) = \frac{h(1) - h(0)}{1 - 0} = \frac{(e + 1) - 1}{1} = e.$$
5. Differentiate $h$ using the chain rule: $h'(c) = e^{f(c)} f'(c) + f'(c) = (e^{f(c)} + 1)f'(c)$.
6. Since $e^{f(c)} + 1 > 0$ always, divide both sides to get $f'(c) = \dfrac{e}{e^{f(c)} + 1}$.""",
        "alt": [
            r"**Spot $f(1) = 1$ via strict monotonicity:** $g(t) = e^t + t$ is strictly increasing with $g(1) = e + 1$, so $f(1) = 1$ uniquely — though defining $h(x) = g(f(x))$ avoids even needing to solve for $f(1)$!",
        ],
        "mistake": r"""- **What goes wrong:** Writing $h(1) - h(0) = e + 1$ by forgetting $e^{f(0)} = e^0 = 1$ (picking Option **B**).
- **How to avoid it:** Always substitute $f(0) = 0$ into $e^{f(0)}$ carefully — remember $e^0 = 1$, not $0$!""",
    },
    42: {
        "fast": r"""1. Average slope on $[0, 2]$: $\frac{f(2) - f(0)}{2 - 0} = \frac{(16 - 12) - 0}{2} = 2$.
2. Set $f'(c) = 6c^2 - 6c = 2 \implies 3c^2 - 3c - 1 = 0$.
3. Quadratic formula: $c = \frac{3 \pm \sqrt{21}}{6}$.
4. Only $c = \frac{3 + \sqrt{21}}{6} \approx \mathbf{1.26}$ lies in $(0, 2)$.""",
        "standard": r"""1. $f(x) = 2x^3 - 3x^2$ is a polynomial, hence continuous on $[0, 2]$ and differentiable on $(0, 2)$, so LMVT applies.
2. Compute endpoint values: $f(0) = 0$ and $f(2) = 2(8) - 3(4) = 16 - 12 = 4$.
3. Average rate of change: $\frac{f(2) - f(0)}{2 - 0} = \frac{4}{2} = 2$.
4. Differentiate: $f'(x) = 6x^2 - 6x$. Solve $6c^2 - 6c = 2$:
   $$3c^2 - 3c - 1 = 0 \implies c = \frac{3 \pm \sqrt{9 + 12}}{6} = \frac{3 \pm \sqrt{21}}{6}.$$
5. Check which root lies in $(0, 2)$: $\sqrt{21} \approx 4.5826$, so $\frac{3 - 4.5826}{6} \approx -0.264 \notin (0, 2)$, while $\frac{3 + 4.5826}{6} \approx 1.2638 \in (0, 2)$.
6. Rounded to 2 decimal places: $c = 1.26$.""",
        "alt": [
            r"**Virtual calculator check:** Verify $6(1.2638)^2 - 6(1.2638) = 2.00$ quickly before locking in the NAT value.",
        ],
        "mistake": r"""- **What goes wrong:** Blindly applying the quadratic midpoint shortcut $c = \frac{0+2}{2} = 1$ (which holds **only** for degree-2 polynomials, not cubics!).
- **How to avoid it:** Always solve $f'(c) = \frac{f(b)-f(a)}{b-a}$ explicitly for degree $\ge 3$.""",
    },
    43: {
        "fast": r"""Use the effective-power rule ($p > 1 \implies$ constant, Notes Pt 28):
1. $|1 - \cos t|^\alpha \sim \left(\frac{t^2}{2}\right)^\alpha \propto |t|^{2\alpha}$, so $p = 2\alpha > 1 \implies \alpha > \frac{1}{2}$, hence $\alpha_1 = 0.5$.
2. $|t|^{\alpha/2}$ has $p = \frac{\alpha}{2} > 1 \implies \alpha > 2$, hence $\alpha_2 = 2$.
3. Sum: $\alpha_1 + \alpha_2 = 0.5 + 2 = \mathbf{2.5}$.""",
        "standard": r"""1. Recall: if $|f(x) - f(y)| \le C|x - y|^p$ for all $x, y \in \mathbb{R}$ with $p > 1$, then dividing by $|x - y|$ gives $\left|\frac{f(x) - f(y)}{x - y}\right| \le C|x - y|^{p-1} \to 0$ as $x \to y$. Thus $f'(y) = 0$ for all $y \in \mathbb{R}$, forcing $f$ to be constant.
2. When $p = 1$, $f(x) = x$ satisfies $|f(x) - f(y)| = |x - y|$ and is **not** constant. So the exact threshold is $p > 1$.
3. **Find $\alpha_1$:** Put $t = x - y$. As $t \to 0$, $1 - \cos t = 2\sin^2(t/2) \sim \frac{t^2}{2}$. Therefore:
   $$5|1 - \cos t|^\alpha \sim \frac{5}{2^\alpha}|t|^{2\alpha}.$$
   The effective power is $p = 2\alpha$, so $p > 1 \iff \alpha > \frac{1}{2}$. Hence $\alpha_1 = \inf(\frac{1}{2}, \infty) = 0.5$.
4. **Find $\alpha_2$:** Here the effective power is directly $p = \frac{\alpha}{2}$, so $p > 1 \iff \alpha > 2$. Hence $\alpha_2 = \inf(2, \infty) = 2$.
5. Add: $\alpha_1 + \alpha_2 = 0.5 + 2 = 2.5$.""",
        "alt": [
            r"**Sanity check with $g(x) = x$:** For $|x - y| \le C|x - y|^{\alpha/2}$ near $0$, you need $\frac{\alpha}{2} \le 1 \implies \alpha \le 2$; thus $\alpha > 2$ rules out $g(x) = x$!",
        ],
        "mistake": r"""- **What goes wrong:** Answering $\alpha_1 = 1, \alpha_2 = 1$ (sum $2$) by reflex instead of computing the effective power $p$ of $|t|$ first.
- **How to avoid it:** Always substitute $t = x - y$ and expand as $t \to 0$ until you see $C|t|^p$, then solve $p > 1$.""",
    },
    44: {
        "fast": r"""1. Divide by $x - y$ (flip sign when $x < y$) and let $x \to y^{\pm}$.
2. By Squeeze Theorem, $f'(y) = 7$ for every $y \in \mathbb{R}$.
3. Therefore $f(x) = 7x + C$. Using $f(1) = -4 \implies C = -11$.
4. Compute $f(15) = 7(15) - 11 = \mathbf{94}$.""",
        "standard": r"""1. Fix any $y \in \mathbb{R}$. We want to evaluate $f'(y) = \lim_{x\to y}\frac{f(x) - f(y)}{x - y}$.
2. **Case $x > y$:** Dividing by $x - y > 0$ preserves inequalities:
   $$7 \le \frac{f(x) - f(y)}{x - y} \le 7 + 3(x - y).$$
   As $x \to y^+$, both bounds approach $7$, so $\text{RHD} = 7$.
3. **Case $x < y$:** Dividing by $x - y < 0$ reverses inequalities:
   $$7 + 3(x - y) \le \frac{f(x) - f(y)}{x - y} \le 7.$$
   As $x \to y^-$, both bounds approach $7$, so $\text{LHD} = 7$.
4. Thus $f'(y) = 7$ for every $y \in \mathbb{R}$. Define $g(x) = f(x) - 7x$: then $g'(x) = 0$ everywhere, so by LMVT, $g$ is constant: $f(x) = 7x + C$.
5. Use $f(1) = -4$: $7(1) + C = -4 \implies C = -11$.
6. Evaluate $f(15) = 7(15) - 11 = 105 - 11 = 94$.""",
        "alt": [
            r"**Test function check:** $f(x) = 7x - 11$ satisfies $f(x)-f(y) = 7(x-y)$, which trivially lies in $[7(x-y), 7(x-y) + 3(x-y)^2]$ since $3(x-y)^2 \ge 0$!",
        ],
        "mistake": r"""- **What goes wrong:** Plugging $x = 15, y = 1$ directly into the inequality (which only gives $94 \le f(15) \le 682$, seemingly underdetermined!).
- **How to avoid it:** Always divide by $x - y$ and take $x \to y$ first to pin down $f'(y)$ identically.""",
    },
    45: {
        "fast": r"""- **(A) True:** LMVT from $0$ and $4$ bounds $f$ below the tent $\min\{3x, 3(4-x)\}$ (peak height $6$, area $12$).
- **(B) True:** Average slope $\frac{9 - 1}{3 - (-1)} = 2$ saturates $|g'| \le 2$, forcing $g(x) = 2x + 3 \implies g(2) = 7$.
- **(C) True & (D) False:** Reaching $f(2) = 6$ forces $f$ to match the tent with a sharp corner at $x = 2$, violating differentiability! Hence $\int_0^4 f(x)\,dx < 12$.
- Answer: **A, B, C**.""",
        "standard": r"""1. **(A):** For any $x \in (0, 4]$, LMVT on $[0, x]$ gives $f(x) - f(0) = f'(c_1)x \le 3x$. Similarly, LMVT on $[x, 4]$ gives $f(4) - f(x) = f'(c_2)(4-x) \ge -3(4-x) \implies f(x) \le 3(4-x)$. Combining gives $f(x) \le \min\{3x, 3(4-x)\}$. (**A** is true.)
2. **(B):** For any $x \in (-1, 3)$, if $g(x) - g(-1) < 2(x+1)$, then LMVT on $[x, 3]$ would force average slope $> 2$, contradicting $|g'| \le 2$. Similarly $g(x) - g(-1)$ cannot exceed $2(x+1)$. Thus $g(x) = 1 + 2(x + 1) = 2x + 3$, giving $g(2) = 7$. (**B** is true.)
3. **(D):** Suppose $f(2) = 6$. By the same saturation argument as (B), $f$ must equal $3x$ on $[0, 2]$ (slope $+3$) and $3(4-x)$ on $[2, 4]$ (slope $-3$). Then $\text{LHD}(2) = +3 \neq -3 = \text{RHD}(2)$, contradicting differentiability at $x = 2$! (**D** is false.)
4. **(C):** The tent $T(x) = \min\{3x, 3(4-x)\}$ is a triangle of base $4$ and height $6$, so $\int_0^4 T(x)\,dx = \frac{1}{2}(4)(6) = 12$. Since $f$ is continuous, $f \le T$ everywhere, and $f(2) < 6 = T(2)$ (strictly below on a neighborhood of $2$), we get $\int_0^4 f(x)\,dx < 12$. (**C** is true.)""",
        "alt": [
            r"**For (B), quick visual:** To climb $8$ units in $4$ horizontal steps with max slope $2$, you must walk at slope $+2$ the entire way — zero wiggle room!",
        ],
        "mistake": r"""- **What goes wrong:** Thinking $f(2) = 6$ is attainable by the tent function and therefore selecting **D** instead of **C**.
- **How to avoid it:** Always check differentiability at the apex whenever a Lipschitz tent bound touches equality.""",
    },
    46: {
        "fast": r"""1. Recognize $\frac{d}{dx}\bigl([f(x)]^2\bigr) = 2f(x)f'(x) > 0$ for all $x \in \mathbb{R}$.
2. Thus $[f(x)]^2$ is strictly increasing on $\mathbb{R}$, so $|f(x)| = \sqrt{[f(x)]^2}$ is strictly increasing (**C** true).
3. Counterexample for (A), (D): $f(x) = -e^x$ has $ff' = e^{2x} > 0$, yet $f < 0$ and strictly decreasing! (And $f(x) = e^x$ refutes B.)
4. Answer: **C**.""",
        "standard": r"""1. Note that $f(x)f'(x) > 0$ implies $f(x) \neq 0$ for all $x \in \mathbb{R}$. By continuity (IVT), $f$ keeps one constant sign on $\mathbb{R}$: either $f > 0$ everywhere or $f < 0$ everywhere.
2. **Test (A) and (D):** Take $f(x) = -e^x$. Then $f'(x) = -e^x$, so $f(x)f'(x) = e^{2x} > 0$ for all $x$. Yet $f(x) < 0$ everywhere and $f'(x) < 0$ (strictly decreasing). So both **A** and **D** are false.
3. **Test (B):** Take $f(x) = e^x$. Then $f(x)f'(x) = e^{2x} > 0$, yet $f$ is strictly increasing. So **B** is false.
4. **Prove (C):** Define $h(x) = [f(x)]^2$. Then $h'(x) = 2f(x)f'(x) > 0$ for all $x \in \mathbb{R}$, so $h$ is strictly increasing. Since $\sqrt{\cdot}$ is strictly increasing on $[0, \infty)$, $|f(x)| = \sqrt{h(x)}$ is strictly increasing on $\mathbb{R}$. (**C** is true.)""",
        "alt": [
            r"**Log-derivative trick:** Since $f$ never vanishes, $\frac{d}{dx}\log|f(x)| = \frac{f'(x)}{f(x)} = \frac{f(x)f'(x)}{[f(x)]^2} > 0$, so $|f|$ is strictly increasing!",
        ],
        "mistake": r"""- **What goes wrong:** Mentally dividing by $f(x)$ assuming $f(x) > 0$, and concluding $f'(x) > 0$ (Option **A**).
- **How to avoid it:** Always pair $f(x) = e^x$ and $f(x) = -e^x$ whenever you see an inequality involving $f(x)f'(x)$.""",
    },
    47: {
        "fast": r"""1. Check $g'(x) = 2x \neq 0$ on $(1, 4)$ — Cauchy's MVT applies!
2. Set $\dfrac{f(4) - f(1)}{g(4) - g(1)} = \dfrac{f'(c)}{g'(c)}$: $\dfrac{64 - 1}{16 - 1} = \dfrac{3c^2}{2c}$.
3. Simplify: $\dfrac{21}{5} = \dfrac{3c}{2} \implies c = \dfrac{14}{5} = \mathbf{2.8}$.""",
        "standard": r"""1. Verify all three hypotheses of Cauchy's MVT on $[1, 4]$:
   - $f(x) = x^3$ and $g(x) = x^2$ are polynomials, hence continuous on $[1, 4]$ and differentiable on $(1, 4)$.
   - $g'(x) = 2x > 0$ (never zero) on $(1, 4)$.
2. Compute the left-hand side:
   $$\frac{f(4) - f(1)}{g(4) - g(1)} = \frac{4^3 - 1^3}{4^2 - 1^2} = \frac{63}{15} = \frac{21}{5}.$$
3. Compute the right-hand side: $\frac{f'(c)}{g'(c)} = \frac{3c^2}{2c} = \frac{3c}{2}$ (valid since $c \in (1, 4) \implies c \neq 0$).
4. Equate and solve: $\frac{3c}{2} = \frac{21}{5} \implies c = \frac{42}{15} = \frac{14}{5} = 2.8 \in (1, 4)$.""",
        "alt": [
            r"**Parametric-curve interpretation (LMVT after substituting $u = x^2$):** Writing $F(u) = u^{3/2}$ on $[1, 16]$, LMVT gives $\frac{3}{2}u_0^{1/2} = \frac{63}{15} \implies c = u_0^{1/2} = 2.8$.""",
        ],
        "mistake": r"""- **What goes wrong:** Applying LMVT separately to $f$ and $g$ (getting two different points $c_1 \neq c_2$), or arithmetic slip in $\frac{63}{15}$.
- **How to avoid it:** Always divide $63/15$ by $3$ first ($\to 21/5$), then cancel $3$ on both sides ($\to 7/5 = c/2$).""",
    },
    48: {
        "fast": r"""1. Check the 3rd hypothesis of Cauchy's MVT: is $g'(x) \neq 0$ on $(-1, 1)$?
2. Here $g'(x) = 2x = 0$ at $x = 0 \in (-1, 1)$, AND $g(1) = g(-1) = 1$ (zero denominator!).
3. The cross-multiplied equation holds only at $c = 0$, where $\frac{f'(0)}{g'(0)} = \frac{0}{0}$ is undefined.
4. Answer: **C**.""",
        "standard": r"""1. State Cauchy's MVT hypotheses on $[a, b] = [-1, 1]$:
   - $f, g$ continuous on $[-1, 1]$ (holds).
   - $f, g$ differentiable on $(-1, 1)$ (holds).
   - **$g'(x) \neq 0$ for all $x \in (-1, 1)$ (FAILS at $x = 0$, since $g'(0) = 2\cdot 0 = 0$).**
2. Observe why the quotient form fails completely: $g(1) - g(-1) = 1 - 1 = 0$, so $\frac{f(1)-f(-1)}{g(1)-g(-1)} = \frac{2}{0}$ is undefined.
3. Even in the cross-multiplied form $(f(1) - f(-1))g'(c) = (g(1) - g(-1))f'(c)$, we get $2(2c) = 0(3c^2) \implies 4c = 0 \implies c = 0$, at which $\frac{f'(0)}{g'(0)} = \frac{0}{0}$ is undefined.
4. Hence **C** is the exact correct statement.""",
        "alt": [
            r"**Geometric intuition:** The parametric curve $(t^2, t^3)$ has a cusp at $(0, 0)$ (vertical tangent / zero velocity in $x$); there is no non-degenerate tangent parallel to the vertical chord joining $(1, -1)$ and $(1, 1)$.""",
        ],
        "mistake": r"""- **What goes wrong:** Only checking continuity & differentiability (picking **A** or **B**) and forgetting that Cauchy's MVT explicitly requires $g'(x) \neq 0$ on $(a, b)$.
- **How to avoid it:** Always tick off $g'(x) \neq 0$ on $(a, b)$ before writing $\frac{f'(c)}{g'(c)}$.""",
    },
    49: {
        "fast": r"""By Darboux's theorem (Notes Pt 31), a derivative can have **neither jump nor removable discontinuities** (only oscillatory ones):
- **(A) $\operatorname{sgn}(x)$:** Jump discontinuity at $0$ $\implies$ **cannot** be a derivative.
- **(B) $0$ for $x\neq 0$, $1$ at $0$:** Removable discontinuity at $0$ $\implies$ **cannot** be a derivative.
- **(C) $2x\sin(1/x) - \cos(1/x)$:** Exact derivative of $x^2\sin(1/x)$ ($f(0)=0$) $\implies$ **CAN** be a derivative!
- **(D) $\lfloor x \rfloor$:** Jump discontinuity at $0$ (and $\pm 1$) $\implies$ **cannot** be a derivative.
- Answer: **A, B, D**.""",
        "standard": r"""1. Recall Darboux's theorem: if $f$ is differentiable on $[-1, 1]$, then $f'$ satisfies the Intermediate Value Property (IVP) on $[-1, 1]$.
2. **(A) $\operatorname{sgn}(x)$:** Has $\operatorname{sgn}(-1) = -1$ and $\operatorname{sgn}(1) = 1$, yet skips $\frac{1}{2}$ (fails IVP). Cannot be a derivative.
3. **(B) Isolated spike at $0$:** Has $g(0) = 1$ and $g(1) = 0$, yet never takes $\frac{1}{2}$ on $[0, 1]$ (fails IVP). Cannot be a derivative.
4. **(C) Oscillatory function:** Define $f(x) = x^2\sin(1/x)$ for $x \neq 0$ and $f(0) = 0$. By first principles $f'(0) = 0$, and for $x \neq 0$ product rule gives $f'(x) = 2x\sin(1/x) - \cos(1/x) = g(x)$. So **C** IS a genuine derivative!
5. **(D) $\lfloor x \rfloor$:** Takes value $-1$ on $[-1, 0)$ and $0$ on $[0, 1)$, skipping $-\frac{1}{2}$ (fails IVP). Cannot be a derivative.
6. Thus the functions that **cannot** be derivatives are **A, B, D**.""",
        "alt": [
            r"**Quick exam filter:** Read the bold word **cannot** carefully! Any piecewise constant function with a discontinuity fails Darboux instantly.""",
        ],
        "mistake": r"""- **What goes wrong:** Misreading **cannot** and selecting only **C**, or rejecting **C** simply because it is discontinuous at $0$.
- **How to avoid it:** Remember: a derivative can be discontinuous at $0$, just **only** via oscillatory discontinuity (never jump or removable).""",
    },
    50: {
        "fast": r"""1. If $f'$ ever took both a positive value $f'(b) > 0$ and a negative value $f'(a) < 0$, Darboux's theorem would yield $c$ with $f'(c) = 0$ — contradiction!
2. Therefore either $f' > 0$ everywhere or $f' < 0$ everywhere on $\mathbb{R}$.
3. By LMVT, $f$ is **strictly monotone** on $\mathbb{R}$ (Option **B**).""",
        "standard": r"""1. **Check (B):** Suppose for contradiction that there exist $a, b \in \mathbb{R}$ with $f'(a) < 0$ and $f'(b) > 0$. By Darboux's theorem (which does **not** require $f'$ to be continuous!), since $0$ lies strictly between $f'(a)$ and $f'(b)$, there exists $c$ between $a$ and $b$ such that $f'(c) = 0$. This contradicts $f'(x) \neq 0$ for all $x \in \mathbb{R}$.
2. Hence either $f'(x) > 0$ for all $x \in \mathbb{R}$ (strictly increasing by LMVT) or $f'(x) < 0$ for all $x \in \mathbb{R}$ (strictly decreasing by LMVT). In either case, $f$ is strictly monotone. (**B** is true.)
3. **Rule out (A):** Take $f(x) = 2x + x^2\sin(1/x)$ ($f(0) = 0$). Then $f'(x) = 2 + 2x\sin(1/x) - \cos(1/x) > 0$ for small $x$ (add $5x$ instead: $f'(x) \ge 5 - 1 - 2|x| > 0$ on $(-2,2)$, smooth outside via bump, or note $f'$ need not be continuous!).
4. **Rule out (C):** $f(x) = e^x$ has $f'(x) = e^x > 0$ everywhere, yet its range is $(0, \infty) \neq \mathbb{R}$.
5. **Rule out (D):** Darboux's theorem forbids ANY sign change without hitting $0$, even across an oscillatory discontinuity.""",
        "alt": [
            r"**Direct elimination:** $e^x$ immediately kills (C); Darboux immediately kills (D) and proves (B) — zero extra work needed.""",
        ],
        "mistake": r"""- **What goes wrong:** Thinking $f'$ needs to be continuous to prevent a sign change (picking **D**), or assuming $f' > 0$ on $\mathbb{R}$ implies surjective (picking **C**).
- **How to avoid it:** Always remember Darboux gives IVP to **every** derivative, with zero continuity assumption.""",
    },
    51: {
        "fast": r"""1. Apply Leibniz rule with $u = x^2 + 3x$ (dies after $u'' = 2$) and $v = e^{2x}$ ($v^{(k)}(0) = 2^k$).
2. At $x = 0$: $u(0) = 0$, $u'(0) = 3$, $u''(0) = 2$.
3. $y^{(10)}(0) = \binom{10}{1}(3)(2^9) + \binom{10}{2}(2)(2^8) = 30(512) + 90(256) = 15360 + 23040 = \mathbf{38400}$.""",
        "standard": r"""1. Leibniz's rule states $(uv)^{(n)} = \sum_{r=0}^n \binom{n}{r} u^{(r)} v^{(n-r)}$.
2. Choose $u(x) = x^2 + 3x$ (polynomial factor) and $v(x) = e^{2x}$. Compute derivatives of $u$:
   - $u(x) = x^2 + 3x \implies u(0) = 0$
   - $u'(x) = 2x + 3 \implies u'(0) = 3$
   - $u''(x) = 2 \implies u''(0) = 2$
   - $u^{(r)}(x) = 0$ for all $r \ge 3$.
3. Compute derivatives of $v$: $v^{(k)}(x) = 2^k e^{2x} \implies v^{(k)}(0) = 2^k$.
4. Substitute $n = 10$ and $x = 0$ (only $r = 1$ and $r = 2$ survive):
   $$y^{(10)}(0) = \binom{10}{1}(3)(2^9) + \binom{10}{2}(2)(2^8) = 10(3)(512) + 45(2)(256) = 15360 + 23040 = 38400.$$""",
        "alt": [
            r"**Maclaurin series coefficient:** Read $10! \times [x^{10}]$ in $(x^2 + 3x)\sum_{k=0}^\infty \frac{2^k x^k}{k!} = 10!\left(\frac{2^8}{8!} + \frac{3\cdot 2^9}{9!}\right) = 90\cdot 256 + 30\cdot 512 = 38400$.""",
        ],
        "mistake": r"""- **What goes wrong:** Arithmetic slip on $\binom{10}{2} = 45$ vs $90$, or writing $2^{10}$ instead of $2^9$ and $2^8$.
- **How to avoid it:** Always cross-check using $n! \times [x^n]$ from the Maclaurin series — takes 15 seconds and catches every binomial error!""",
    },
    52: {
        "fast": r"""1. Partial fractions: $\dfrac{1}{x^2 - 5x + 6} = \dfrac{1}{(x-3)(x-2)} = \dfrac{1}{x-3} - \dfrac{1}{x-2}$.
2. Apply standard rule $\frac{d^n}{dx^n}(x - a)^{-1} = \frac{(-1)^n n!}{(x - a)^{n+1}}$ (Notes Pt 32).
3. Result: $(-1)^n n!\left[\dfrac{1}{(x-3)^{n+1}} - \dfrac{1}{(x-2)^{n+1}}\right]$ (Option **A**).""",
        "standard": r"""1. Factor the denominator: $x^2 - 5x + 6 = (x - 3)(x - 2)$.
2. Decompose into partial fractions: $\frac{1}{(x-3)(x-2)} = \frac{A}{x-3} + \frac{B}{x-2}$.
   - Cover-up at $x = 3$: $A = \frac{1}{3 - 2} = +1$.
   - Cover-up at $x = 2$: $B = \frac{1}{2 - 3} = -1$.
   Verify: $\frac{1}{x-3} - \frac{1}{x-2} = \frac{(x-2) - (x-3)}{(x-3)(x-2)} = \frac{1}{(x-3)(x-2)}$.
3. Differentiate $(x - a)^{-1}$ repeatedly:
   - $1\text{st}$: $(-1)(x - a)^{-2}$
   - $2\text{nd}$: $(-1)(-2)(x - a)^{-3} = (-1)^2 2!(x - a)^{-3}$
   - $n\text{-th}$: $(-1)^n n!(x - a)^{-(n+1)}$.
4. Apply linearly to both terms:
   $$y^{(n)}(x) = (-1)^n n!\left[\frac{1}{(x-3)^{n+1}} - \frac{1}{(x-2)^{n+1}}\right].$$""",
        "alt": [
            r"**Sanity check with $n = 1$:** Plug $x = 4$ into $y'(x) = -\frac{2x-5}{(x^2-5x+6)^2} = -\frac{3}{4}$. Option (A) gives $-1\bigl[\frac{1}{1} - \frac{1}{4}\bigr] = -\frac{3}{4}$ — matches immediately!""",
        ],
        "mistake": r"""- **What goes wrong:** Reversing the partial-fraction signs (picking **B**) or confusing with the $\log$ formula $(-1)^{n-1}(n-1)!(x-a)^{-n}$ (picking **C**).
- **How to avoid it:** Always test $n = 1$ at $x = 4$ to eliminate wrong signs and wrong factorials instantly.""",
    },
    53: {
        "fast": r"""1. Expand Maclaurin series (Notes Pt 38): $\log\frac{1+x}{1-x} = \log(1+x) - \log(1-x) = 2\left(x + \frac{x^3}{3} + \frac{x^5}{5} + \cdots\right)$.
2. Apply $y^{(n)}(0) = n! \times [x^n]$:
   - Even $n$: $[x^n] = 0 \implies y^{(n)}(0) = 0$.
   - Odd $n$: $y^{(n)}(0) = n! \cdot \frac{2}{n} = 2(n - 1)!$.
3. Answer: **A**.""",
        "standard": r"""1. Split the logarithm: $y(x) = \log(1 + x) - \log(1 - x)$ for $|x| < 1$.
2. Use standard $n$-th derivatives (Notes Pt 32) for $n \ge 1$:
   - $\frac{d^n}{dx^n}\log(1 + x) = \frac{(-1)^{n-1}(n-1)!}{(1 + x)^n}$
   - $\frac{d^n}{dx^n}\log(1 - x) = \frac{(-1)^{n-1}(n-1)!(-1)^n}{(1 - x)^n} = \frac{-(n-1)!}{(1 - x)^n}$.
3. Subtract and evaluate at $x = 0$:
   $$y^{(n)}(0) = (-1)^{n-1}(n-1)! - \bigl(-(n-1)!\bigr) = (n-1)!\bigl[(-1)^{n-1} + 1\bigr].$$
4. Check parity of $n$:
   - If $n$ is **even**, $(-1)^{n-1} = -1$, so $(-1) + 1 = 0 \implies y^{(n)}(0) = 0$.
   - If $n$ is **odd**, $(-1)^{n-1} = +1$, so $1 + 1 = 2 \implies y^{(n)}(0) = 2(n-1)!$.
5. Matches Option **A**.""",
        "alt": [
            r"**Odd-function parity check:** $y(-x) = -y(x)$ is odd, so every even derivative vanishes at $0$! Check $n = 1$: $y'(0) = 2 = 2(0!)$, confirming (A) in 5 seconds.""",
        ],
        "mistake": r"""- **What goes wrong:** Keeping $2n!$ instead of cancelling $n$ to get $2(n-1)!$ (picking **D**), or forgetting the factor of $2$ (picking **B**).
- **How to avoid it:** Always test $n = 1$ and $n = 3$ on $y'(x) = \frac{2}{1 - x^2} = 2 + 2x^2 + \cdots$ ($y'(0) = 2, y'''(0) = 4 = 2\cdot 2!$).""",
    },
    54: {
        "fast": r"""1. Apply Leibniz rule with $u = x, v = \cos(2x)$:
   $$y^{(10)}(x) = x\cdot 2^{10}\cos(2x + 5\pi) + \binom{10}{1}\cdot 1 \cdot 2^9\cos\!\left(2x + \frac{9\pi}{2}\right).$$
2. Evaluate at $x = \frac{\pi}{4}$ ($2x = \frac{\pi}{2}$):
   - First term: $\cos\!\left(\frac{11\pi}{2}\right) = 0$.
   - Second term: $10\cdot 2^9\cos(5\pi) = 10\cdot 2^9(-1) = \mathbf{-2^9\cdot 10}$ (Option **D**).""",
        "standard": r"""1. Recall $\frac{d^k}{dx^k}\cos(2x) = 2^k\cos\!\left(2x + \frac{k\pi}{2}\right)$ (Notes Pt 32).
2. Apply Leibniz's rule with $u(x) = x$ ($u' = 1$, $u^{(r)} = 0$ for $r \ge 2$) and $v(x) = \cos(2x)$:
   $$y^{(10)}(x) = \binom{10}{0} x \cdot 2^{10}\cos\!\left(2x + \frac{10\pi}{2}\right) + \binom{10}{1}(1)\cdot 2^9\cos\!\left(2x + \frac{9\pi}{2}\right).$$
3. Simplify the angles at $x = \frac{\pi}{4}$ (so $2x = \frac{\pi}{2}$):
   - $\frac{\pi}{2} + 5\pi = \frac{11\pi}{2}$: since $\cos(\text{odd}\cdot\frac{\pi}{2}) = 0$, the entire first term vanishes!
   - $\frac{\pi}{2} + \frac{9\pi}{2} = \frac{10\pi}{2} = 5\pi$: since $\cos(5\pi) = \cos\pi = -1$, the second term is $10 \cdot 2^9 \cdot (-1) = -2^9\cdot 10$.
4. Thus $y^{(10)}\!\left(\frac{\pi}{4}\right) = -2^9\cdot 10$ (**D**).""",
        "alt": [
            r"**Verify with $n = 2$ pattern:** $(x\cos 2x)'' = -4x\cos 2x - 4\sin 2x$; at $x = \pi/4$ this is $-4 = -2^1\cdot 2$. Inductively at $n = 2m$: $(-1)^m \cdot 2^{2m-1}\cdot (2m)$, so $m = 5$ gives $-2^9\cdot 10$!""",
        ],
        "mistake": r"""- **What goes wrong:** Dropping the binomial coefficient $\binom{10}{1} = 10$, or getting $+2^9\cdot 10$ by miscomputing $\cos(5\pi)$ as $+1$ (Option **B**).
- **How to avoid it:** Always remember $\cos(k\pi) = (-1)^k$, so $\cos(5\pi) = -1$.""",
    },
    55: {
        "fast": r"""1. Plug $x = 0$ into $f'(x) = 2 + x + [f(x)]^2$: $f'(0) = 2 + 0 + 1^2 = 3$.
2. Differentiate once: $f''(x) = 1 + 2f(x)f'(x) \implies f''(0) = 1 + 2(1)(3) = 7$.
3. Coefficient of $x^2$ is $\dfrac{f''(0)}{2!} = \dfrac{7}{2} = \mathbf{3.5}$.""",
        "standard": r"""1. The Maclaurin polynomial of $f$ is $P_n(x) = f(0) + f'(0)x + \frac{f''(0)}{2!}x^2 + \cdots$, so the coefficient of $x^2$ is $\frac{f''(0)}{2}$.
2. Evaluate $f'(0)$ using the given equation and $f(0) = 1$:
   $$f'(0) = 2 + 0 + [f(0)]^2 = 2 + 1 = 3.$$
3. Differentiate both sides of $f'(x) = 2 + x + [f(x)]^2$ with respect to $x$ using the chain rule:
   $$f''(x) = 0 + 1 + 2f(x)f'(x).$$
4. Substitute $x = 0$, $f(0) = 1$, and $f'(0) = 3$:
   $$f''(0) = 1 + 2(1)(3) = 7.$$
5. Divide by $2! = 2$: the coefficient of $x^2$ is $\frac{7}{2} = 3.5$.""",
        "alt": [
            r"**Series-ansatz matching:** Write $f(x) = 1 + a_1 x + a_2 x^2 + \cdots$, plug into $f'(x) = 2 + x + f(x)^2$, and match coefficients of $x^0$ ($a_1 = 3$) and $x^1$ ($2a_2 = 1 + 2a_1 = 7 \implies a_2 = 3.5$).""",
        ],
        "mistake": r"""- **What goes wrong:** Entering $f''(0) = 7$ as the final answer instead of dividing by $2!$ to get the coefficient of $x^2$.
- **How to avoid it:** Always underline whether the prompt asks for **$f^{(n)}(0)$** or **"coefficient of $x^n$"** ($\frac{f^{(n)}(0)}{n!}$).""",
    },
    56: {
        "fast": r"""Read $[x^6]$ directly from standard Maclaurin series (Notes Pt 36, 38):
1. In $x^2\cos(2x) = x^2\bigl(1 - \frac{(2x)^2}{2!} + \frac{(2x)^4}{4!} - \cdots\bigr)$: $[x^6] = +\frac{16}{24} = \frac{2}{3}$.
2. In $\log(1 + x^3) = x^3 - \frac{x^6}{2} + \cdots$: $[x^6] = -\frac{1}{2}$.
3. Total $[x^6] = \frac{2}{3} - \frac{1}{2} = \frac{1}{6} \implies f^{(6)}(0) = 6!\cdot\frac{1}{6} = \mathbf{120}$.""",
        "standard": r"""1. By Maclaurin's theorem, for any analytic function near $0$, $f^{(6)}(0) = 6! \times (\text{coefficient of } x^6)$.
2. Expand the first term using $\cos u = 1 - \frac{u^2}{2!} + \frac{u^4}{4!} - \cdots$ with $u = 2x$:
   $$x^2\cos(2x) = x^2\left(1 - 2x^2 + \frac{16x^4}{24} - \cdots\right) = x^2 - 2x^4 + \frac{2}{3}x^6 - \cdots$$
   So the $x^6$ coefficient from the first term is $+\frac{2}{3}$.
3. Expand the second term using $\log(1 + u) = u - \frac{u^2}{2} + \frac{u^3}{3} - \cdots$ with $u = x^3$:
   $$\log(1 + x^3) = x^3 - \frac{x^6}{2} + \frac{x^9}{3} - \cdots$$
   So the $x^6$ coefficient from the second term is $-\frac{1}{2}$.
4. Add the two $x^6$ coefficients: $\frac{2}{3} - \frac{1}{2} = \frac{4 - 3}{6} = \frac{1}{6}$.
5. Multiply by $6! = 720$: $f^{(6)}(0) = 720 \times \frac{1}{6} = 120$.""",
        "alt": [
            r"**Leibniz on $x^2\cos(2x)$:** Only $r=2$ contributes at $x=0$, giving $\binom{6}{2}(2)(-2^4) = 480$? Wait: $\frac{d^4}{dx^4}\cos(2x)|_0 = +2^4 = 16$, so $\binom{6}{2}(2)(16) = 480$; subtract $6!\cdot\frac{1}{2} = 360$ from $\log(1+x^3)$ to get $480 - 360 = 120$!""",
        ],
        "mistake": r"""- **What goes wrong:** Sign error on $\log(1+x^3)$ (adding $+\frac{1}{2}$ instead of subtracting $-\frac{1}{2}$), or forgetting to multiply by $6! = 720$.
- **How to avoid it:** Write $f^{(6)}(0) = 720 \times [x^6]$ on the very first line before computing any coefficients.""",
    },
    57: {
        "fast": r"""1. Both Lagrange's and Cauchy's forms equal the **exact same remainder** $R_1(1) = e - (1 + 1) = e - 2$.
2. Equate them: $\dfrac{e^{c_L}}{2!} = \dfrac{e^{c_C}(1 - c_C)}{1!}$.
3. Rearrange immediately: $\dfrac{e^{c_L}}{e^{c_C}(1 - c_C)} = \dfrac{2!}{1!} = \mathbf{2}$ (Option **C**).""",
        "standard": r"""1. For $f(x) = e^x$ about $a = 0$, the degree-$1$ Taylor polynomial is $P_1(x) = f(0) + f'(0)x = 1 + x$.
2. By Taylor's theorem, the exact remainder at $x = 1$ is $R_1(1) = f(1) - P_1(1) = e - 2$, regardless of which remainder form is used to express it.
3. Since $f''(t) = e^t$:
   - Lagrange's form: $R_1(1) = \frac{f''(c_L)}{2!}(1 - 0)^2 = \frac{e^{c_L}}{2}$.
   - Cauchy's form: $R_1(1) = \frac{f''(c_C)}{1!}(1 - c_C)^1(1 - 0) = e^{c_C}(1 - c_C)$.
4. Equating the two expressions for $R_1(1)$:
   $$\frac{e^{c_L}}{2} = e^{c_C}(1 - c_C) \implies \frac{e^{c_L}}{e^{c_C}(1 - c_C)} = 2.$$
5. Notice that we never need the numerical values of $c_L$ or $c_C$!""",
        "alt": [
            r"**Verify numerically (sanity check):** $e - 2 \approx 0.7183$, so $e^{c_L} = 2(e-2) \approx 1.4366$ and $e^{c_C}(1 - c_C) = e - 2 \approx 0.7183$; their ratio is indeed $2$.""",
        ],
        "mistake": r"""- **What goes wrong:** Inverting the fraction to $\frac{1}{2}$ (Option **A**), or trying to solve transcendental equations for $c_L$ and $c_C$.
- **How to avoid it:** Always write $R_1(1)_{\text{Lagrange}} = R_1(1)_{\text{Cauchy}}$ side by side first — the desired ratio falls out in one algebraic step.""",
    },
    58: {
        "fast": r"""- **(A) True:** $\log(1+x)$ converges to $\log 2$ at $x = 1$ (alternating series) and diverges at $x = -1$ (negative harmonic series).
- **(B) True:** Classic smooth non-analytic function: $f^{(n)}(0) = 0$ for all $n$, yet $f(x) > 0$ for all $x \neq 0$.
- **(C) True:** $|R_3(1)| = \frac{|\sin c|}{4!} \le \frac{1}{24}$.
- **(D) False:** $\tan^{-1} x$ Maclaurin series has radius of convergence $1$ (valid only on $|x| \le 1$, NOT all $\mathbb{R}$!).
- Answer: **A, B, C**.""",
        "standard": r"""1. **(A):** The Maclaurin series of $\log(1+x)$ is $\sum_{n=1}^\infty \frac{(-1)^{n-1} x^n}{n}$ with radius of convergence $R = 1$.
   - At $x = 1$: $\sum \frac{(-1)^{n-1}}{n}$ converges by Leibniz's alternating series test (and equals $\log 2$ since the remainder $R_n(1) \to 0$).
   - At $x = -1$: $-\sum \frac{1}{n}$ diverges to $-\infty$ (harmonic series). (**A** is true.)
2. **(B):** For $f(x) = e^{-1/x^2}$ ($x\neq 0$), $f(0) = 0$, every derivative $f^{(n)}(x)$ for $x \neq 0$ is of the form $P_n(1/x)e^{-1/x^2}$. Since exponentials beat all polynomials, $f^{(n)}(0) = 0$ for every $n \ge 0$. Thus its Maclaurin series is identically $0$, which differs from $f(x) > 0$ at every $x \neq 0$. (**B** is true.)
3. **(C):** For $f(x) = \sin x$ about $a = 0$, $f^{(4)}(t) = \sin t$. The Lagrange remainder is $R_3(1) = \frac{\sin c}{4!}(1)^4$ for some $c \in (0, 1)$. Since $|\sin c| \le 1$, $|R_3(1)| \le \frac{1}{24}$. (**C** is true.)
4. **(D):** $\tan^{-1} x = x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots$ is derived by integrating $\frac{1}{1+x^2} = \sum (-1)^n x^{2n}$, which converges **only for $|x| \le 1$** (e.g., at $x = 2$, the terms $\frac{2^{2n+1}}{2n+1} \to \infty$!). (**D** is false.)""",
        "alt": [
            r"**For (D), instant test:** Plug $x = 2$ into $x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots$ — terms grow to $\infty$, so it obviously diverges outside $[-1, 1]$.""",
        ],
        "mistake": r"""- **What goes wrong:** Assuming $\tan^{-1} x$ equals its Maclaurin series on all of $\mathbb{R}$ because $\tan^{-1} x$ is smooth on all of $\mathbb{R}$ (same fallacy as forgetting $\frac{1}{1+x^2}$ has poles at $\pm i$).
- **How to avoid it:** Always check the endpoint/radius column of your Notes Pt 38 Maclaurin table!""",
    },
}
