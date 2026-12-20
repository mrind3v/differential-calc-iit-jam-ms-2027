# Expanded multiline solutions for Q84–Q108 (DC-21 to DC-26).

PROBLEMS = {
    84: {
        "fast": r"""Use Notes Pt 52 limit definitions directly ($f_x(0,0) = f_y(0,0) = 0$):
1. For $x \neq 0$: $f_y(x, 0) = \lim_{k\to 0}\frac{f(x, k)}{k} = \frac{3x^3}{x^2} = 3x \implies f_{xy}(0, 0) = \lim_{h\to 0}\frac{3h - 0}{h} = 3$.
2. For $y \neq 0$: $f_x(0, y) = \lim_{h\to 0}\frac{f(h, y)}{h} = \frac{-2y^3}{y^2} = -2y \implies f_{yx}(0, 0) = \lim_{k\to 0}\frac{-2k - 0}{k} = -2$.
3. Difference: $f_{xy}(0, 0) - f_{yx}(0, 0) = 3 - (-2) = \mathbf{5}$.""",
        "standard": r"""1. First check the first-order partials at $(0, 0)$: since $f(x, 0) = 0$ and $f(0, y) = 0$ identically, we have $f_x(0, 0) = 0$ and $f_y(0, 0) = 0$.
2. **Compute $f_{xy}(0, 0) = \frac{\partial}{\partial x}\!\left(\frac{\partial f}{\partial y}\right)\Big|_{(0,0)}$:**
   - First find $f_y(h, 0)$ for $h \neq 0$:
     $$f_y(h, 0) = \lim_{k\to 0}\frac{f(h, k) - f(h, 0)}{k} = \lim_{k\to 0}\frac{h(3h^2 - 2k^2)}{h^2 + k^2} = \frac{3h^3}{h^2} = 3h.$$
   - Next differentiate w.r.t. $x$ at $(0, 0)$:
     $$f_{xy}(0, 0) = \lim_{h\to 0}\frac{f_y(h, 0) - f_y(0, 0)}{h} = \lim_{h\to 0}\frac{3h - 0}{h} = 3.$$
3. **Compute $f_{yx}(0, 0) = \frac{\partial}{\partial y}\!\left(\frac{\partial f}{\partial x}\right)\Big|_{(0,0)}$:**
   - First find $f_x(0, k)$ for $k \neq 0$:
     $$f_x(0, k) = \lim_{h\to 0}\frac{f(h, k) - f(0, k)}{h} = \lim_{h\to 0}\frac{k(3h^2 - 2k^2)}{h^2 + k^2} = \frac{-2k^3}{k^2} = -2k.$$
   - Next differentiate w.r.t. $y$ at $(0, 0)$:
     $$f_{yx}(0, 0) = \lim_{k\to 0}\frac{f_x(0, k) - f_x(0, 0)}{k} = \lim_{k\to 0}\frac{-2k - 0}{k} = -2.$$
4. Subtract carefully: $f_{xy}(0, 0) - f_{yx}(0, 0) = 3 - (-2) = 5$.""",
        "alt": [
            r"**Leading-term pattern:** For $f = \frac{xy(ax^2 + by^2)}{x^2 + y^2}$, $f_{xy}(0,0)$ simply reads off the $x^2$ coefficient ($a = 3$) and $f_{yx}(0,0)$ reads off the $y^2$ coefficient ($b = -2$)!""",
        ],
        "mistake": r"""- **What goes wrong:** Assuming $f_{xy} = f_{yx}$ (answering $0$), or reversing the differentiation order convention (answering $-5$).
- **How to avoid it:** Always write out the outer derivative explicitly: $f_{xy} = \frac{\partial}{\partial x}(f_y)$ differentiates $f_y(h, 0)$ with respect to $h$.""",
    },
    85: {
        "fast": r"""Since $f = 0$ on both coordinate axes, $f_x(0, 0) = f_y(0, 0) = 0$.
1. For $x \neq 0$: $f_y(x, 0) = \lim_{k\to 0}\frac{x^2\tan^{-1}(k/x) - k^2\tan^{-1}(x/k)}{k} = x \implies f_{xy}(0, 0) = 1$.
2. For $y \neq 0$: $f_x(0, y) = \lim_{h\to 0}\frac{h^2\tan^{-1}(y/h) - y^2\tan^{-1}(h/y)}{h} = -y \implies f_{yx}(0, 0) = -1$.
3. Pair $\bigl(f_{xy}(0,0),\, f_{yx}(0,0)\bigr) = \mathbf{(1, -1)}$ (Option **A**).""",
        "standard": r"""1. On the axes, $f(x, 0) = 0$ and $f(0, y) = 0$, so $f_x(0, 0) = 0$ and $f_y(0, 0) = 0$.
2. **Compute $f_y(x, 0)$ for fixed $x \neq 0$:**
   $$f_y(x, 0) = \lim_{k\to 0}\frac{f(x, k) - 0}{k} = \lim_{k\to 0}\left[x^2\frac{\tan^{-1}(k/x)}{k} - k\tan^{-1}\!\left(\frac{x}{k}\right)\right].$$
   - First term: $\frac{\tan^{-1}(k/x)}{k/x} \cdot \frac{x^2}{x} \to 1 \cdot x = x$ (using $\frac{\tan^{-1} u}{u} \to 1$).
   - Second term: since $|\tan^{-1}(x/k)| \le \frac{\pi}{2}$ is bounded, $|k\tan^{-1}(x/k)| \le \frac{\pi}{2}|k| \to 0$.
   Thus $f_y(x, 0) = x$, so $f_{xy}(0, 0) = \lim_{h\to 0}\frac{h - 0}{h} = 1$.
3. **Compute $f_x(0, y)$ for fixed $y \neq 0$:** By antisymmetry $f(y, x) = -f(x, y)$:
   $$f_x(0, y) = \lim_{h\to 0}\left[h\tan^{-1}\!\left(\frac{y}{h}\right) - y^2\frac{\tan^{-1}(h/y)}{h}\right] = 0 - y = -y.$$
   Hence $f_{yx}(0, 0) = \lim_{k\to 0}\frac{-k - 0}{k} = -1$.
4. Thus $(f_{xy}(0, 0), f_{yx}(0, 0)) = (1, -1)$ (**A**).""",
        "alt": [
            r"**Antisymmetry shortcut:** Since $f(y, x) = -f(x, y)$, we automatically have $f_{yx}(0, 0) = -f_{xy}(0, 0)$, so once you compute $f_{xy}(0, 0) = 1$, (A) is forced without a second limit!""",
        ],
        "mistake": r"""- **What goes wrong:** Swapping the order convention $(f_{xy}, f_{yx})$ and picking **B** $(-1, 1)$, or thinking $k\tan^{-1}(x/k)$ doesn't vanish because $x/k \to \infty$.
- **How to avoid it:** Remember $|\tan^{-1}(u)| < \frac{\pi}{2}$ is **bounded** for all real $u$, so multiplying by $k \to 0$ always yields $0$.""",
    },
    86: {
        "fast": r"""- **(A) False:** Refuted by **Q84** and **Q85** (both $f_{xy}, f_{yx}$ exist at $(0, 0)$ yet disagree!).
- **(B) True:** Schwarz / Clairaut's theorem (Notes Pt 52).
- **(C) True:** $x^3 y + y^2 e^x$ is $C^\infty$ everywhere, so mixed partials agree at $(1, 2)$ (both equal $3x^2 + 2ye^x$).
- **(D) False:** **Q84** IS homogeneous of degree $2$ and smooth on $\mathbb{R}^2\setminus\{(0,0)\}$, yet $f_{xy}(0,0) = 3 \neq -2 = f_{yx}(0,0)$!
- Answer: **B, C**.""",
        "standard": r"""1. **(A):** Existence of $f_{xy}(0,0)$ and $f_{yx}(0,0)$ alone is NOT sufficient for equality. Counterexample: $f(x,y) = \frac{xy(x^2-y^2)}{x^2+y^2}$ ($f(0,0)=0$) has $f_{xy}(0,0) = 1$ and $f_{yx}(0,0) = -1$. (**A** is false.)
2. **(B):** By Clairaut's (Schwarz's) theorem, if $f_{xy}$ and $f_{yx}$ exist in an open neighborhood of $(0, 0)$ and are continuous at $(0, 0)$, then $f_{xy}(0, 0) = f_{yx}(0, 0)$. (**B** is true.)
3. **(C):** For $f(x, y) = x^3 y + y^2 e^x$, compute directly:
   - $f_y = x^3 + 2ye^x \implies f_{xy} = 3x^2 + 2ye^x \implies f_{xy}(1, 2) = 3 + 4e$.
   - $f_x = 3x^2 y + y^2 e^x \implies f_{yx} = 3x^2 + 2ye^x \implies f_{yx}(1, 2) = 3 + 4e$.
   They agree (and $f$ is $C^\infty$). (**C** is true.)
4. **(D):** Check **Q84**: $f(tx, ty) = \frac{t^2 xy \cdot t^2(3x^2-2y^2)}{t^2(x^2+y^2)} = t^2 f(x, y)$ (homogeneous of degree $2$), and it is $C^\infty$ away from $(0, 0)$, yet $f_{xy}(0,0) = 3 \neq -2 = f_{yx}(0,0)$! (**D** is false.)""",
        "alt": [
            r"**Direct verification for (D):** Even simpler, the function in **Q85**, $x^2\tan^{-1}(y/x) - y^2\tan^{-1}(x/y)$, is also homogeneous of degree $2$ and smooth away from the axes!""",
        ],
        "mistake": r"""- **What goes wrong:** Assuming degree-$2$ homogeneity guarantees $f_{xy}(0,0) = f_{yx}(0,0)$ (selecting **D**), or overlooking continuity in **A**.
- **How to avoid it:** Always link Schwarz/Clairaut to **continuity** of the mixed partials — never just existence or homogeneity.""",
    },
    87: {
        "fast": r"""1. Using the exact same calculation as **Q84**:
   - $f_y(x, 0) = \lim_{k\to 0}\frac{x(x^2 + \alpha k^2)}{x^2 + k^2} = x \implies f_{xy}(0, 0) = 1$.
   - $f_x(0, y) = \lim_{h\to 0}\frac{y(h^2 + \alpha y^2)}{h^2 + y^2} = \alpha y \implies f_{yx}(0, 0) = \alpha$.
2. Equate: $1 = \alpha \implies \alpha = \mathbf{1}$ (Option **C**).""",
        "standard": r"""1. Note $f(x, 0) = f(0, y) = 0$, so $f_x(0, 0) = f_y(0, 0) = 0$.
2. **Compute $f_{xy}(0, 0)$:** For $x \neq 0$,
   $$f_y(x, 0) = \lim_{k\to 0}\frac{f(x, k) - 0}{k} = \lim_{k\to 0}\frac{x(x^2 + \alpha k^2)}{x^2 + k^2} = \frac{x^3}{x^2} = x.$$
   Therefore $f_{xy}(0, 0) = \lim_{h\to 0}\frac{h - 0}{h} = 1$.
3. **Compute $f_{yx}(0, 0)$:** For $y \neq 0$,
   $$f_x(0, y) = \lim_{h\to 0}\frac{f(h, y) - 0}{h} = \lim_{h\to 0}\frac{y(h^2 + \alpha y^2)}{h^2 + y^2} = \frac{\alpha y^3}{y^2} = \alpha y.$$
   Therefore $f_{yx}(0, 0) = \lim_{k\to 0}\frac{\alpha k - 0}{k} = \alpha$.
4. Set $f_{xy}(0, 0) = f_{yx}(0, 0)$: $\alpha = 1$.
5. (Sanity check: when $\alpha = 1$, $f(x, y) = \frac{xy(x^2+y^2)}{x^2+y^2} = xy$ everywhere, which is a smooth polynomial with $f_{xy} = f_{yx} = 1$!)""",
        "alt": [
            r"**Algebraic cancellation eye-test:** Setting $\alpha = 1$ makes $(x^2 + \alpha y^2)$ cancel the denominator $(x^2 + y^2)$ identically, turning $f$ into $xy$!""",
        ],
        "mistake": r"""- **What goes wrong:** Guessing $\alpha = -1$ (Option **A**) because $\frac{xy(x^2-y^2)}{x^2+y^2}$ is the most famous Peano counterexample (that's precisely the one where $f_{xy} \neq f_{yx}$!).
- **How to avoid it:** Always substitute $\alpha$ back into $f$: $\alpha = 1$ collapses $f$ to $xy$ immediately.""",
    },
    88: {
        "fast": r"""1. Apply Euler to $f(x, y) = \sin u = \frac{x^3 + y^3}{\sqrt{x} + \sqrt{y}}$, which is homogeneous of degree $n = 3 - \frac{1}{2} = \frac{5}{2}$.
2. Euler gives $xf_x + yf_y = \frac{5}{2}f \implies (\cos u)(xu_x + yu_y) = \frac{5}{2}\sin u$.
3. Divide by $\cos u$: $xu_x + yu_y = \mathbf{\frac{5}{2}\tan u}$ (Option **B**).""",
        "standard": r"""1. Because $\sin^{-1}$ is not homogeneous, rewrite the equation as:
   $$f(x, y) = \sin u(x, y) = \frac{x^3 + y^3}{x^{1/2} + y^{1/2}}.$$
2. Check homogeneity of $f$: for any $t > 0$,
   $$f(tx, ty) = \frac{t^3(x^3 + y^3)}{t^{1/2}(x^{1/2} + y^{1/2})} = t^{3 - 1/2} f(x, y) = t^{5/2} f(x, y).$$
   So $f$ is homogeneous of degree $n = \frac{5}{2}$.
3. Apply Euler's theorem to $f$: $x f_x + y f_y = \frac{5}{2} f$.
4. Use the chain rule: $f_x = (\cos u)u_x$ and $f_y = (\cos u)u_y$. Substitute:
   $$x(\cos u)u_x + y(\cos u)u_y = \frac{5}{2}\sin u \implies (\cos u)(xu_x + yu_y) = \frac{5}{2}\sin u.$$
5. Since the argument of $\sin^{-1}$ lies in $(0, 1)$, $u \in (0, \frac{\pi}{2})$, so $\cos u > 0$. Dividing by $\cos u$ gives:
   $$xu_x + yu_y = \frac{5}{2}\tan u.$$""",
        "alt": [
            r"**General formula for $u = g^{-1}(f)$:** $xu_x + yu_y = n \cdot \frac{g(u)}{g'(u)}$. For $g(u) = \sin u$, that gives $\frac{5}{2}\cdot\frac{\sin u}{\cos u} = \frac{5}{2}\tan u$ instantly!""",
        ],
        "mistake": r"""- **What goes wrong:** Writing $\frac{5}{2}\sin u$ (forgetting to divide by $g'(u) = \cos u$, Option **A**), or using $n = 3 - 2 = 1$.
- **How to avoid it:** Always write $f = g(u)$, apply Euler to $f$, and remember the chain-rule derivative $g'(u)$ on the LHS.""",
    },
    89: {
        "fast": r"""1. Let $H(a, b) = \int_0^b \int_0^a f(u, v)\,du\,dv$, so $h(x) = H(x, x^2)$.
2. By multivariable chain rule (Notes Pt 54):
   $$h'(x) = H_a(x, x^2)\cdot 1 + H_b(x, x^2)\cdot 2x = \int_0^{x^2} f(x, v)\,dv + 2x\int_0^x f(u, x^2)\,du.$$
3. Plug in $x = 1$: $h'(1) = \displaystyle\int_0^1 f(1, v)\,dv + 2\int_0^1 f(u, 1)\,du$ (Option **C**).""",
        "standard": r"""1. Define the two-variable function $H(a, b) = \int_0^b \left(\int_0^a f(u, v)\,du\right)dv$. Then $h(x) = H(a(x), b(x))$ with $a(x) = x$ and $b(x) = x^2$.
2. Compute the partial derivatives of $H$ using FTC (since $f$ is continuous, the order of integration may be swapped):
   - $H_a(a, b) = \frac{\partial}{\partial a}\int_0^b \left(\int_0^a f(u, v)\,du\right)dv = \int_0^b f(a, v)\,dv$.
   - $H_b(a, b) = \frac{\partial}{\partial b}\int_0^b \left(\int_0^a f(u, v)\,du\right)dv = \int_0^a f(u, b)\,du$.
3. Apply the multivariable chain rule: $h'(x) = H_a(a(x), b(x))\,a'(x) + H_b(a(x), b(x))\,b'(x)$:
   $$h'(x) = \left(\int_0^{x^2} f(x, v)\,dv\right)\cdot 1 + \left(\int_0^x f(u, x^2)\,du\right)\cdot 2x.$$
4. Evaluate at $x = 1$:
   $$h'(1) = \int_0^1 f(1, v)\,dv + 2\int_0^1 f(u, 1)\,du.$$""",
        "alt": [
            r"**Test with $f(u, v) = u$:** Then $h(x) = x^2 \cdot \frac{x^2}{2} = \frac{x^4}{2} \implies h'(1) = 2$. Check (C): $\int_0^1 1\,dv + 2\int_0^1 u\,du = 1 + 2(\frac{1}{2}) = 2$ ✓! (Whereas B gives $1 + \frac{1}{2} = 1.5$ and A gives $1$.)""",
        ],
        "mistake": r"""- **What goes wrong:** Dropping the chain-rule factor $2$ from $\frac{d}{dx}(x^2) = 2x$ (picking Option **B**), or naively applying 1D FTC twice to get $f(1, 1)$ (Option **A**).
- **How to avoid it:** Always verify integral-derivative MCQs in 10 seconds with a tiny asymmetric test function like $f(u, v) = u$!""",
    },
    90: {
        "fast": r"""1. Check homogeneity degree of $u = \frac{x^4 + x^2y^2 + y^4}{x + y}$: $n = 4 - 1 = 3$.
2. Apply 2nd-order Euler's theorem (Notes Pt 55):
   $$x^2 u_{xx} + 2xy u_{xy} + y^2 u_{yy} = n(n - 1)u = 3(2)u = 6u.$$
3. Evaluate $u(1, 1) = \frac{1 + 1 + 1}{1 + 1} = \frac{3}{2} \implies 6 \times \frac{3}{2} = \mathbf{9}$.""",
        "standard": r"""1. Verify homogeneity for $t > 0$:
   $$u(tx, ty) = \frac{t^4(x^4 + x^2 y^2 + y^4)}{t(x + y)} = t^3 u(x, y).$$
   Thus $u$ is homogeneous of degree $n = 3$ (and smooth near $(1, 1)$ since $1 + 1 = 2 \neq 0$).
2. First-order Euler gives $x u_x + y u_y = 3u$.
3. Differentiate this identity w.r.t. $x$ and $y$, multiply by $x$ and $y$ respectively, and add (2nd-order Euler's theorem):
   - $x(u_x + xu_{xx} + yu_{yx}) + y(xu_{xy} + u_y + yu_{yy}) = 3(xu_x + yu_y) = 9u$.
   - Subtract $(xu_x + yu_y) = 3u$ from both sides:
     $$x^2 u_{xx} + 2xy u_{xy} + y^2 u_{yy} = 9u - 3u = 6u = n(n - 1)u.$$
4. Evaluate $u(1, 1) = \frac{1^4 + 1^2(1^2) + 1^4}{1 + 1} = \frac{3}{2}$.
5. Answer: $6 \times \frac{3}{2} = 9$.""",
        "alt": [
            r"**1-variable slice check ($y = x$):** By symmetry, $u(x, x) = \frac{3}{2}x^3$, whose 2nd derivative gives $x^2 \frac{d^2}{dx^2}u(x, x) = 6u(x, x) = 9x^3$; at $x = 1$ this equals $9$!""",
        ],
        "mistake": r"""- **What goes wrong:** Using $n^2 u = 9u$ instead of $n(n - 1)u = 6u$, or computing all three second partials manually (slow and error-prone).
- **How to avoid it:** Sanity-check the $n(n-1)$ formula on $u(x, y) = x^3$: $x^2(6x) + 0 + 0 = 6x^3 = 3(2)u$!""",
    },
    91: {
        "fast": r"""1. Compute $F_x = 3x^2 + y^2$ and $F_y = 2xy - 6y^2$.
2. At $(1, 2)$: $F_x = 3 + 4 = 7$ and $F_y = 4 - 24 = -20$.
3. Implicit slope: $y'(1) = -\dfrac{F_x}{F_y} = -\dfrac{7}{-20} = 0.35$.
4. Linear approx.: $y(1.02) \approx 2 + 0.35(0.02) = \mathbf{2.007}$ (Option **B**).""",
        "standard": r"""1. Confirm $(1, 2)$ lies on the curve: $F(1, 2) = 1^3 + 1(2^2) - 2(2^3) + 11 = 1 + 4 - 16 + 11 = 0$.
2. Compute partial derivatives of $F(x, y) = x^3 + xy^2 - 2y^3 + 11$:
   - $F_x(x, y) = 3x^2 + y^2 \implies F_x(1, 2) = 3(1) + 4 = 7$.
   - $F_y(x, y) = 2xy - 6y^2 \implies F_y(1, 2) = 2(1)(2) - 6(4) = 4 - 24 = -20 \neq 0$.
3. By the implicit function formula (total differential $dF = F_x dx + F_y dy = 0$):
   $$y'(1) = \left.\frac{dy}{dx}\right|_{(1,2)} = -\frac{F_x(1, 2)}{F_y(1, 2)} = -\frac{7}{-20} = \frac{7}{20} = 0.35.$$
4. With $dx = 1.02 - 1 = 0.02$, we get $dy \approx 0.35 \times 0.02 = 0.007$.
5. Therefore $y(1.02) \approx 2 + 0.007 = 2.007$ (**B**).""",
        "alt": [
            r"**Direct implicit differentiation:** Differentiate $3x^2 + y^2 + 2xy y' - 6y^2 y' = 0$ and plug in $(1, 2)$: $7 - 20y' = 0 \implies y' = 0.35$ (avoids remembering the minus sign!).""",
        ],
        "mistake": r"""- **What goes wrong:** Dropping the minus sign in $-\frac{F_x}{F_y}$ (giving $1.993$, Option **A**), or doubling the step error (Option **C**).
- **How to avoid it:** Always write $F_x\,dx + F_y\,dy = 0$ explicitly before solving for $dy/dx$ — impossible to lose the minus sign!""",
    },
    92: {
        "fast": r"""Always check $\nabla f = (0, 0)$ **first** (Notes Pt 56–57):
- $f_x = 2x - 2y - 4$, $f_y = -2x + 6y + 8$.
- At $P(1, -1)$: $f_x = 0, f_y = 0$ (**CP!**). Hessian: $r = 2, s = -2, t = 6 \implies rt - s^2 = 8 > 0, r > 0$ $\implies$ **local minimum**.
- At $Q(1, 0)$: $f_x = -2 \neq 0 \implies$ **NOT a critical point**.
- Answer: **B**.""",
        "standard": r"""1. Compute the gradient $\nabla f = (f_x, f_y)$:
   $$f_x = 2x - 2y - 4, \qquad f_y = -2x + 6y + 8.$$
2. **Test $P(1, -1)$:**
   - $f_x(1, -1) = 2(1) - 2(-1) - 4 = 0$.
   - $f_y(1, -1) = -2(1) + 6(-1) + 8 = 0$.
   So $P$ IS a critical point! Now compute Hessian entries: $r = f_{xx} = 2$, $s = f_{xy} = -2$, $t = f_{yy} = 6$.
   Since $rt - s^2 = 2(6) - (-2)^2 = 12 - 4 = 8 > 0$ and $r = 2 > 0$, $P(1, -1)$ is a **local minimum**.
3. **Test $Q(1, 0)$:**
   - $f_x(1, 0) = 2(1) - 0 - 4 = -2 \neq 0$ (and $f_y(1, 0) = 6 \neq 0$).
   Because $\nabla f(Q) \neq (0, 0)$, $Q$ is **NOT a critical point** — do NOT apply the Hessian test to $Q$!
4. Matches Option **B**.""",
        "alt": [
            r"**Completing the square:** $f(x, y) = (x - y - 2)^2 + 2(y + 1)^2 - 1$, showing instantly that $(1, -1)$ is the unique global minimum and no other point is critical!""",
        ],
        "mistake": r"""- **What goes wrong:** Evaluating the constant Hessian ($rt - s^2 = 8 > 0$) at $Q(1, 0)$ without checking $\nabla f(Q) = (0, 0)$ first.
- **How to avoid it:** Make "Step 0: plug into $f_x$ and $f_y$" an automatic reflex before touching $r, s, t$.""",
    },
    93: {
        "fast": r"""Separable form $f(x, y) = g(x) - g(y)$ with $g(u) = 3u^2 - \frac{1}{4}u^4$:
1. $g'(u) = u(6 - u^2) = 0 \implies u \in \{0, \pm\sqrt{6}\} \implies 3 \times 3 = \mathbf{9}$ CPs (**A** true).
2. Diagonal Hessian ($s = 0$): $r = g''(x) = 6 - 3x^2$, $t = -g''(y) = 3y^2 - 6$.
   - $(\sqrt{6}, 0)$: $r = -12 < 0, t = -6 < 0 \implies$ local max (**B** true).
   - $(0, -\sqrt{6})$: $r = 6 > 0, t = 12 > 0 \implies$ local min (**C** true).
   - $(\sqrt{6}, \sqrt{6})$: $r = -12 < 0, t = 12 > 0 \implies$ saddle (**D** true).
3. Answer: **A, B, C, D**.""",
        "standard": r"""1. Notice $f(x, y) = g(x) - g(y)$ where $g(u) = 3u^2 - \frac{1}{4}u^4$. Therefore:
   $$f_x = g'(x) = 6x - x^3 = x(6 - x^2), \qquad f_y = -g'(y) = -y(6 - y^2).$$
2. Setting $f_x = 0$ gives $x \in \{0, \sqrt{6}, -\sqrt{6}\}$ ($3$ choices); setting $f_y = 0$ gives $y \in \{0, \sqrt{6}, -\sqrt{6}\}$ ($3$ choices). All $3 \times 3 = 9$ pairs $(x, y)$ are critical points! (**A** is true.)
3. Second derivatives: $r = f_{xx} = 6 - 3x^2$, $s = f_{xy} = 0$, $t = f_{yy} = 3y^2 - 6$. So $\det H = rt$.
4. Classify each requested point:
   - **$P_1(\sqrt{6}, 0)$:** $r = 6 - 18 = -12$, $t = 0 - 6 = -6 \implies rt = +72 > 0$ and $r < 0 \implies$ **local maximum**. (**B** true.)
   - **$P_2(0, -\sqrt{6})$:** $r = 6$, $t = 18 - 6 = 12 \implies rt = +72 > 0$ and $r > 0 \implies$ **local minimum**. (**C** true.)
   - **$P_3(\sqrt{6}, \sqrt{6})$:** $r = -12$, $t = 12 \implies rt = -144 < 0 \implies$ **saddle point**. (**D** true.)""",
        "alt": [
            r"**1D product shortcut for $g(x) - g(y)$:** Local max of $f$ = (local max of $g$, local min of $g$); local min of $f$ = (local min of $g$, local max of $g$); same type on both = saddle!""",
        ],
        "mistake": r"""- **What goes wrong:** Forgetting the minus sign in $t = -g''(y)$, or undercounting the $3 \times 3 = 9$ combinations (e.g., forgetting cross pairs like $(\sqrt{6}, 0)$).
- **How to avoid it:** Always exploit separability $g(x) - g(y)$ by listing the 1D max/min of $g$ first.""",
    },
    94: {
        "fast": r"""1. Check which options are even critical points! $f_x = 2x(3 - y)$, $f_y = -x^2 - 3y^2 + 6y + 13$.
2. For $(0, 3), (0, -1), (0, 0)$: $f_y(0, 3) = 4$, $f_y(0, -1) = 4$, $f_y(0, 0) = 13$ — **NONE** are CPs!
3. Check $(2, 3)$: $f_x = 0, f_y = -4 + 4 = 0$ (CP!). Hessian: $r = 2(3-3) = 0$, $s = -2x = -4 \implies rt - s^2 = -16 < 0 \implies$ **saddle point**.
4. Answer: **A**.""",
        "standard": r"""1. Compute the first-order partial derivatives:
   $$f_x = 2x(3 - y), \qquad f_y = -x^2 - 3y^2 + 6y + 13.$$
2. Solve $f_x = 0$: either **$x = 0$** or **$y = 3$**.
   - **Branch 1 ($x = 0$):** $-3y^2 + 6y + 13 = 0 \implies 3y^2 - 6y - 13 = 0 \implies y = 1 \pm \frac{4}{\sqrt{3}}$ (neither $3, -1,$ nor $0$!).
   - **Branch 2 ($y = 3$):** $-x^2 - 27 + 18 + 13 = -x^2 + 4 = 0 \implies x = \pm 2$. So $(2, 3)$ and $(-2, 3)$ are critical points.
3. Compute Hessian entries:
   $$r = f_{xx} = 2(3 - y), \qquad s = f_{xy} = -2x, \qquad t = f_{yy} = -6y + 6.$$
4. Evaluate at $(2, 3)$: $r = 0$, $s = -4$, $t = -12$. Thus:
   $$rt - s^2 = (0)(-12) - (-4)^2 = -16 < 0 \implies \text{saddle point!}$$
   (Hence **A** is the unique saddle point among the choices.)""",
        "alt": [
            r"**Instant option check:** Plug all 4 options into $(f_x, f_y)$ directly — $(2, 3)$ is the *only* option where $\nabla f = (0, 0)$!""",
        ],
        "mistake": r"""- **What goes wrong:** Dropping the $y = 3$ branch when factoring $2x(3 - y) = 0$, or forgetting $-s^2$ when $r = 0$ and falsely concluding $rt - s^2 = 0$.
- **How to avoid it:** Always write $rt - s^2$ explicitly: whenever $r = 0$ and $s \neq 0$, the point is **automatically** a saddle point!""",
    },
    95: {
        "fast": r"""1. Separable cubic: $f_x = 3x^2 - 12 = 0 \implies x = \pm 2$; $f_y = -3y^2 + 3 = 0 \implies y = \pm 1$.
2. Diagonal Hessian ($s = 0$): $r = 6x$, $t = -6y$.
   - Local max ($r < 0, t < 0$): $(-2, 1) \implies M = -8 - 1 + 24 + 3 + 5 = 23$.
   - Local min ($r > 0, t > 0$): $(2, -1) \implies m = 8 + 1 - 24 - 3 + 5 = -13$.
3. Answer: $M - m = 23 - (-13) = \mathbf{36}$.""",
        "standard": r"""1. Compute first-order partials: $f_x = 3x^2 - 12$ and $f_y = -3y^2 + 3$.
2. Setting both to $0$ yields $x = \pm 2$ and $y = \pm 1$, giving $4$ critical points: $(-2, 1), (-2, -1), (2, 1), (2, -1)$.
3. Compute Hessian: $r = 6x$, $s = 0$, $t = -6y$, so $rt - s^2 = -36xy$.
4. Classify all 4 points:
   - **$(-2, 1)$:** $rt - s^2 = +72 > 0$, $r = -12 < 0 \implies$ **local maximum**. Value: $M = (-2)^3 - 1^3 - 12(-2) + 3(1) + 5 = -8 - 1 + 24 + 3 + 5 = 23$.
   - **$(2, -1)$:** $rt - s^2 = +72 > 0$, $r = +12 > 0 \implies$ **local minimum**. Value: $m = 2^3 - (-1)^3 - 12(2) + 3(-1) + 5 = 8 + 1 - 24 - 3 + 5 = -13$.
   - **$(-2, -1)$ and $(2, 1)$:** $rt - s^2 = -72 < 0 \implies$ **saddle points** (ignore for $M, m$).
5. Compute $M - m = 23 - (-13) = 36$.""",
        "alt": [
            r"**1D separation shortcut:** Write $f(x, y) = (x^3 - 12x) + (-y^3 + 3y) + 5$. Local max/min of $x^3 - 12x$ are $+16$ and $-16$ (spread $32$); local max/min of $-y^3 + 3y$ are $+2$ and $-2$ (spread $4$). Total $M - m = 32 + 4 = 36$!""",
        ],
        "mistake": r"""- **What goes wrong:** Confusing saddle points $(-2, -1)$ (value $19$) and $(2, 1)$ (value $-9$) with extrema, or slipping a sign in $m = -13$.
- **How to avoid it:** Always check the sign of $r = 6x$ **and** $t = -6y$ independently (both negative for max, both positive for min).""",
    },
    96: {
        "fast": r"""Classic **Peano surface** ($rt - s^2 = 0$ at $(0, 0)$):
1. Along **every** straight line $y = mx$: $f(x, mx) = m^2 x^2 + O(x^3) > 0$ (and $f(x, 0) = 4x^4 > 0$) — deceptive!
2. Along the parabola $y = 2x^2$ (between $y = x^2$ and $y = 4x^2$): $f(x, 2x^2) = (x^2)(-2x^2) = -2x^4 < 0$!
3. Meanwhile $f(0, y) = y^2 > 0$. Both signs occur near $(0, 0) \implies$ **saddle point** (Option **C**).""",
        "standard": r"""1. Verify $(0, 0)$ is a critical point with degenerate Hessian: expanding gives $f(x, y) = y^2 - 5x^2 y + 4x^4$. Thus $f_x(0, 0) = f_y(0, 0) = 0$, $r = 0$, $s = 0$, $t = 2$, so $rt - s^2 = 0$ (inconclusive).
2. **Why straight lines fool you:**
   - Along $y = mx$ ($m \neq 0$): $f(x, mx) = x^2(m^2 - 5mx + 4x^2) > 0$ for all sufficiently small $x \neq 0$.
   - Along $y = 0$: $f(x, 0) = 4x^4 > 0$ for all $x \neq 0$.
   - Along $x = 0$: $f(0, y) = y^2 > 0$ for all $y \neq 0$.
   So $f$ genuinely has a strict local minimum at $0$ along **every straight line** through the origin!
3. **Check the sign regions of the factored form:** $f(x, y) = (y - x^2)(y - 4x^2)$ is strictly **negative** everywhere strictly between the two parabolas $y = x^2$ and $y = 4x^2$.
4. Specifically, along $y = 2x^2$, $f(x, 2x^2) = (2x^2 - x^2)(2x^2 - 4x^2) = -2x^4 < 0$ for all $x \neq 0$, while $f(0, y) = y^2 > 0$.
5. Since $f$ takes both positive and negative values in every disk around $(0, 0)$, $(0, 0)$ is a **saddle point** (**C**).""",
        "alt": [
            r"**Zero-curve region sketch:** Sketch the two parabolas $y = x^2$ and $y = 4x^2$ meeting at $(0, 0)$ — the crescent between them has $f < 0$ and reaches arbitrarily close to the origin!""",
        ],
        "mistake": r"""- **What goes wrong:** Picking **A** after verifying $f(x, mx) > 0$ along every straight line $y = mx$.
- **How to avoid it:** Whenever $rt - s^2 = 0$, **never** trust straight lines alone — always test curves matching the vanishing factor (here $y = 2x^2$).""",
    },
    97: {
        "fast": r"""1. Check Hessian at $(0, 0)$: $r = 4, s = -4, t = 4 \implies rt - s^2 = 0$ (inconclusive).
2. Move along the **null direction** $y = x$ where the quadratic term $2(x - y)^2$ vanishes identically!
3. Along $y = x$: $f(x, x) = 0 + x^3 + x^3 = 2x^3$, which changes sign across $x = 0$.
4. Therefore $(0, 0)$ is a **saddle point** (Option **C**).""",
        "standard": r"""1. Compute first-order partials: $f_x = 4(x - y) + 3x^2$, $f_y = -4(x - y) + 3y^2$. Both vanish at $(0, 0)$, so $(0, 0)$ is a critical point.
2. Compute Hessian at $(0, 0)$: $r = 4$, $s = -4$, $t = 4$, so $rt - s^2 = 16 - 16 = 0$. The second derivative test gives **no conclusion** — we must check the sign of $f(x, y) - f(0, 0) = f(x, y)$ directly.
3. Because the quadratic part $2(x - y)^2 \ge 0$ vanishes identically along the line $y = x$, restrict $f$ to $y = x$:
   $$f(x, x) = 2(x - x)^2 + x^3 + x^3 = 2x^3.$$
4. For $x > 0$, $f(x, x) = 2x^3 > 0$; for $x < 0$, $f(x, x) = 2x^3 < 0$.
5. Thus $f$ takes both positive and negative values in every neighborhood of $(0, 0)$, proving $(0, 0)$ is a **saddle point** (**C**).""",
        "alt": [
            r"**Eigenvalue null-space view:** The Hessian $\begin{pmatrix} 4 & -4 \\ -4 & 4 \end{pmatrix}$ has eigenvector $(1, 1)$ for eigenvalue $0$, immediately pointing you to test the line $y = x$!""",
        ],
        "mistake": r"""- **What goes wrong:** Choosing **D** ("neither local max, min, nor saddle") because $rt - s^2 = 0$, or picking **A** (local min) because $2(x - y)^2 \ge 0$.
- **How to avoid it:** Always kill the positive-semidefinite quadratic term by setting it to $0$ (here $x = y$) and inspecting the surviving cubic terms.""",
    },
    98: {
        "fast": r"""Check sign of $f(x, y) - f(0, 0) = f(x, y)$ near $(0, 0)$ directly (Notes Pt 58):
- **(A) True:** $f_1 = x^4 + y^4 + 4x^2 y^2 \ge 0$ everywhere, equality only at $(0, 0) \implies$ local & global min.
- **(B) True:** $f_2(x, 0) = 2x^4 > 0$, $f_2(0, y) = -5y^2 < 0 \implies$ saddle.
- **(C) True:** Monkey saddle $f_3(x, 0) = x^3$ changes sign $\implies$ saddle.
- **(D) False:** $f_4(x, 0) = x^4 > 0$, while $f_4(x, x) = -4x^4 < 0 \implies$ **saddle**, NOT local min!
- Answer: **A, B, C**.""",
        "standard": r"""1. **(A) $f_1 = x^4 + y^4 + 4x^2 y^2$:** Every term is non-negative, so $f_1(x, y) \ge 0 = f_1(0, 0)$ for all $(x, y) \in \mathbb{R}^2$ (strictly $> 0$ for $(x, y) \neq (0, 0)$). Hence $(0, 0)$ is a strict local and global minimum. (**A** is true.)
2. **(B) $f_2 = 2x^4 - 5y^2$:** Along the $x$-axis ($y = 0$), $f_2(x, 0) = 2x^4 > 0$ for $x \neq 0$. Along the $y$-axis ($x = 0$), $f_2(0, y) = -5y^2 < 0$ for $y \neq 0$. Both signs occur near $(0, 0) \implies$ saddle point. (**B** is true.)
3. **(C) $f_3 = x^3 - 3xy^2$:** Along the $x$-axis ($y = 0$), $f_3(x, 0) = x^3$, which is $> 0$ for $x > 0$ and $< 0$ for $x < 0$. Both signs occur near $(0, 0) \implies$ saddle point. (**C** is true.)
4. **(D) $f_4 = x^4 + y^4 - 6x^2 y^2$:** Along the $x$-axis, $f_4(x, 0) = x^4 > 0$. However, along the diagonal $y = x$, $f_4(x, x) = x^4 + x^4 - 6x^4 = -4x^4 < 0$ for all $x \neq 0$. Thus $(0, 0)$ is a **saddle point**, NOT a local minimum! (**D** is false.)""",
        "alt": [
            r"**For $x^4 + y^4 + kx^2 y^2$:** Rewrite as $(x^2 - y^2)^2 + (k + 2)x^2 y^2$. It is positive definite iff $k > -2$! Since $k = 4 > -2$ (A works) and $k = -6 < -2$ (D fails).""",
        ],
        "mistake": r"""- **What goes wrong:** Thinking $x^4 + y^4 - 6x^2 y^2$ must be $\ge 0$ because all powers are even (selecting **D**).
- **How to avoid it:** Always test the diagonal $y = x$ on symmetric quartics $x^4 + y^4 + kx^2 y^2$!""",
    },
    99: {
        "fast": r"""1. Group the quadratic terms as a perfect square: $x^2 + 4xy + 4y^2 = (x + 2y)^2$.
2. Complete the square in $u = x + 2y$:
   $$f(x, y) = u^2 - 6u + 14 = (u - 3)^2 + 5 = (x + 2y - 3)^2 + 5.$$
3. Minimum occurs along the entire line $x + 2y = 3$, with global min value $\mathbf{5}$.""",
        "standard": r"""1. Compute the critical-point equations:
   $$f_x = 2x + 4y - 6 = 0, \qquad f_y = 4x + 8y - 12 = 0.$$
   Notice the second equation is exact twice the first, so every point on the line $x + 2y = 3$ is a critical point (and $rt - s^2 = 2(8) - 4^2 = 0$).
2. Set $u = x + 2y$. Then $x^2 + 4xy + 4y^2 = u^2$ and $-6x - 12y = -6u$.
3. Substitute and complete the square in $u$:
   $$f(x, y) = u^2 - 6u + 14 = (u - 3)^2 - 9 + 14 = (x + 2y - 3)^2 + 5.$$
4. Since $(x + 2y - 3)^2 \ge 0$ everywhere with equality on $x + 2y = 3$, the global minimum value is $5$.""",
        "alt": [
            r"**Substitute any point on the CP line:** Plug $(x, y) = (3, 0)$ into $f$: $9 + 0 + 0 - 18 - 0 + 14 = 5$! (Just verify $f_{xx} = 2 > 0$ so it's a min, not a max.)""",
        ],
        "mistake": r"""- **What goes wrong:** Arithmetic error when completing the square (writing $14 - 3 = 11$ instead of $14 - 9 = 5$).
- **How to avoid it:** Always pick a concrete point on the line (like $(3, 0)$) and substitute it directly into the original $f(x, y)$ to cross-check!""",
    },
    100: {
        "fast": r"""1. Unconstrained minimum of $g(x,y) = (x-3)^2 + 2(y-1)^2$ is $(3, 1)$, which is **OUTSIDE** $R = \{0 \le x \le y \le 4\}$ ($x > y$!).
2. Check the 3 boundary edges:
   - $y = x$ ($0 \le x \le 4$): $3x^2 - 10x + 11$, min at $x = \frac{5}{3}$ giving $\frac{8}{3} \approx 2.67$.
   - $x = 0$: $9 + 2(y - 1)^2 \ge 9$.
   - $y = 4$: $(x - 3)^2 + 18 \ge 18$.
3. Global minimum $= \frac{8}{3} \approx \mathbf{2.67}$.""",
        "standard": r"""1. Find interior critical points: $g_x = 2(x - 3) = 0 \implies x = 3$, $g_y = 4(y - 1) = 0 \implies y = 1$. Since $3 > 1$, $(3, 1)$ violates $x \le y$ and lies **outside** $R$.
2. Because $g$ is continuous on the compact triangle $R$ and has no interior CP, the global minimum must lie on the boundary (Notes Pt 60).
3. Check all 3 edges of $R$ (vertices $(0, 0), (0, 4), (4, 4)$):
   - **Edge $y = x$ ($0 \le x \le 4$):** $g(x, x) = (x - 3)^2 + 2(x - 1)^2 = (x^2 - 6x + 9) + (2x^2 - 4x + 2) = 3x^2 - 10x + 11$.
     Setting derivative $6x - 10 = 0$ gives $x = \frac{5}{3} \in [0, 4]$. Value: $3\left(\frac{25}{9}\right) - 10\left(\frac{5}{3}\right) + 11 = \frac{25 - 50 + 33}{3} = \frac{8}{3} \approx 2.6667$.
     Vertices: $g(0, 0) = 11$, $g(4, 4) = 19$.
   - **Edge $x = 0$ ($0 \le y \le 4$):** $g(0, y) = 9 + 2(y - 1)^2 \ge 9$ (min $9$ at $(0, 1)$).
   - **Edge $y = 4$ ($0 \le x \le 4$):** $g(x, 4) = (x - 3)^2 + 18 \ge 18$ (min $18$ at $(3, 4)$).
4. Compare all candidates: global minimum is $\frac{8}{3} \approx 2.67$ (attained at $(\frac{5}{3}, \frac{5}{3})$).""",
        "alt": [
            r"**Lagrange multipliers on $y = x$:** $\nabla g = (2(x-3), 4(y-1)) = \lambda(-1, 1)$ with $y = x$ gives $2(x-3) + 4(x-1) = 0 \implies 6x = 10 \implies x = \frac{5}{3}$ in one line!""",
        ],
        "mistake": r"""- **What goes wrong:** Answering $0$ (from the infeasible unconstrained minimum $(3, 1)$), or forgetting the factor of $2$ in $2(y - 1)^2$.
- **How to avoid it:** Always verify $(x_0, y_0)$ satisfies every inequality of $R$ before accepting it as an interior candidate.""",
    },
    101: {
        "fast": r"""1. Unconstrained minimum $(1, 1)$ has $x + y = 2 < 4$ $\implies$ **outside** $D = \{x + y \ge 4\}$.
2. Minimum must occur on the boundary $x + y = 4$ ($y = 4 - x$):
   $$h(x, 4 - x) = (x - 1)^4 + (3 - x)^4.$$
3. By symmetry (or derivative $= 0$), minimized at $x = 2, y = 2$: $h(2, 2) = 1^4 + 1^4 = \mathbf{2}$ (Option **C**).""",
        "standard": r"""1. Check interior critical points of $h(x, y) = (x - 1)^4 + (y - 1)^4$: $h_x = 4(x-1)^3 = 0, h_y = 4(y-1)^3 = 0$ gives $(1, 1)$ uniquely. Since $1 + 1 = 2 < 4$, $(1, 1)$ is **outside** the closed half-plane $D$.
2. On the boundary line $x + y = 4$, substitute $y = 4 - x$:
   $$\phi(x) = (x - 1)^4 + (3 - x)^4.$$
3. Differentiate: $\phi'(x) = 4(x - 1)^3 - 4(3 - x)^3 = 0 \iff (x - 1)^3 = (3 - x)^3 \iff x - 1 = 3 - x \iff x = 2$.
4. Since $\phi''(x) = 12(x-1)^2 + 12(3-x)^2 > 0$, $x = 2$ (hence $y = 2$) is the unique global minimum on the boundary.
5. Check $x + y > 4$: by shifting toward the line (or Lagrange/convexity), any point with $x + y = c > 4$ has min $2\left(\frac{c-2}{2}\right)^4 > 2(1)^4 = 2$.
6. Thus global minimum on $D$ is $h(2, 2) = 1^4 + 1^4 = 2$ (**C**).""",
        "alt": [
            r"**Power-mean / Jensen inequality:** For $a = x - 1, b = y - 1$ with $a + b \ge 2$: $\frac{a^4 + b^4}{2} \ge \left(\frac{a+b}{2}\right)^4 \ge 1^4 = 1 \implies a^4 + b^4 \ge 2$!""",
        ],
        "mistake": r"""- **What goes wrong:** Choosing $0$ (infeasible point $(1,1)$, Option **A**) or writing $1^4 = 1$ once instead of adding both terms (Option **B**).
- **How to avoid it:** Always check feasibility of $(1, 1)$ in $x + y \ge 4$, and plug $(2, 2)$ into the full expression.""",
    },
    102: {
        "fast": r"""Check interior/edges/corners of triangle $T = \{x \ge 0, y \ge 0, x + y \le 2\}$:
- Edge $y = 0$: $x^2 - x \implies$ min $-\frac{1}{4}$ at $(\frac{1}{2}, 0)$; corners $(0,0) \mapsto 0$, $(2,0) \mapsto 2$.
- Edge $x = 0$: $y^2 \implies$ max $4$ at corner $(0, 2)$.
- Edge $x + y = 2$: $2x^2 - 5x + 4 \implies$ min $\frac{7}{8}$ at $(\frac{5}{4}, \frac{3}{4})$.
- Global max $M = 4$, global min $m = -\frac{1}{4} \implies M + m = \mathbf{3.75}$.""",
        "standard": r"""1. **Interior CPs:** $f_x = 2x - 1 = 0 \implies x = \frac{1}{2}$, $f_y = 2y = 0 \implies y = 0$. The point $(\frac{1}{2}, 0)$ lies on the boundary edge $y = 0$ (no strictly interior CPs). Value: $f(\frac{1}{2}, 0) = \frac{1}{4} - \frac{1}{2} = -\frac{1}{4}$.
2. **Edge $y = 0$ ($0 \le x \le 2$):** $f(x, 0) = x^2 - x = (x - \frac{1}{2})^2 - \frac{1}{4}$. Min is $-\frac{1}{4}$ at $(\frac{1}{2}, 0)$; corners give $f(0, 0) = 0$ and $f(2, 0) = 2$.
3. **Edge $x = 0$ ($0 \le y \le 2$):** $f(0, y) = y^2$. Strictly increasing on $[0, 2]$; min $0$ at $(0, 0)$, max $4$ at $(0, 2)$.
4. **Edge $x + y = 2$ ($0 \le x \le 2$):** $f(x, 2 - x) = x^2 + (2 - x)^2 - x = 2x^2 - 5x + 4$. Derivative $4x - 5 = 0 \implies x = \frac{5}{4} \in [0, 2]$, $y = \frac{3}{4}$. Value: $\frac{25}{16} + \frac{9}{16} - \frac{20}{16} = \frac{14}{16} = \frac{7}{8}$.
5. Compare all candidate values $\left\{-\frac{1}{4}, 0, 2, 4, \frac{7}{8}\right\}$: global max $M = 4$, global min $m = -\frac{1}{4}$.
6. Compute $M + m = 4 + \left(-\frac{1}{4}\right) = 3.75$.""",
        "alt": [
            r"**Distance view:** $f(x, y) = (x - \frac{1}{2})^2 + y^2 - \frac{1}{4}$ is squared distance from $(\frac{1}{2}, 0)$ minus $\frac{1}{4}$! Nearest point is $(\frac{1}{2}, 0)$ itself ($m = -\frac{1}{4}$); farthest corner of the triangle is $(0, 2)$ ($M = 4$)!""",
        ],
        "mistake": r"""- **What goes wrong:** Forgetting corner $(0, 2)$ (missing $M = 4$), or computing $M - m = 4.25$ instead of $M + m = 3.75$.
- **How to avoid it:** Always complete the square on $x^2 + y^2 - x$ to see the distance-from-center geometry instantly.""",
    },
    103: {
        "fast": r"""- **Interior CP:** $f_x = 2x - 2 = 0, f_y = 4y = 0 \implies (1, 0)$ (inside $x^2 + y^2 < 4$), with $f(1, 0) = -1$ (**A** true).
- **Boundary $x^2 + y^2 = 4$:** Set $y^2 = 4 - x^2$ ($x \in [-2, 2]$):
  $$f = x^2 + 2(4 - x^2) - 2x = 8 - x^2 - 2x = 9 - (x + 1)^2.$$
- Max is **$9$** (NOT $8$! **C** false) at $x = -1, y = \pm\sqrt{3}$ (two distinct points! **D** true). Min on boundary is $0$ (at $x = 2$), so global min is $-1$ (**B** true).
- Answer: **A, B, D**.""",
        "standard": r"""1. **Interior CPs:** Solve $f_x = 2x - 2 = 0 \implies x = 1$ and $f_y = 4y = 0 \implies y = 0$. Since $1^2 + 0^2 = 1 < 4$, $(1, 0)$ is strictly inside the closed disc $B$, and $f(1, 0) = 1 + 0 - 2 = -1$. (**A** is true.)
2. **Boundary circle $x^2 + y^2 = 4$:** Eliminate $y^2 = 4 - x^2$. Because $y^2 \ge 0$, the restricted domain is $x \in [-2, 2]$. Substitute:
   $$g(x) = x^2 + 2(4 - x^2) - 2x = 8 - x^2 - 2x = 9 - (x + 1)^2.$$
3. Evaluate $g(x)$ at its vertex and endpoints on $[-2, 2]$:
   - Vertex $x = -1 \in [-2, 2]$: $g(-1) = 9$. Corresponding $y$ satisfies $y^2 = 4 - (-1)^2 = 3 \implies y = \pm\sqrt{3}$, giving **two distinct** boundary points $(-1, \sqrt{3})$ and $(-1, -\sqrt{3})$.
   - Endpoint $x = -2$: $g(-2) = 9 - 1 = 8$.
   - Endpoint $x = 2$: $g(2) = 9 - 9 = 0$.
4. Compare all values $\{-1, 0, 8, 9\}$:
   - Global min $= -1$ at $(1, 0)$. (**B** is true.)
   - Global max $= 9$ (NOT $8$, so **C** is false), attained at $(-1, \pm\sqrt{3})$ (**D** is true).""",
        "alt": [
            r"**Direct bound:** Since $y^2 = 4 - x^2$, notice $f = (x^2 + y^2) + y^2 - 2x = 4 + (4 - x^2) - 2x = 9 - (x + 1)^2$ — saves algebra on the boundary!""",
        ],
        "mistake": r"""- **What goes wrong:** Forgetting to complete the square on the boundary (thinking max is $8$ at $x = 0$, picking **C**), or missing that $x = -1$ produces **two** points $y = \pm\sqrt{3}$.
- **How to avoid it:** Always substitute $y^2 = R^2 - x^2$ with domain $[-R, R]$ and check both vertex and endpoints.""",
    },
    104: {
        "fast": r"""1. Write $f(x, y) = 4x^2 + 6xy - 4y^2 = \mathbf{x}^T A \mathbf{x}$ with symmetric matrix $A = \begin{pmatrix} 4 & 3 \\ 3 & -4 \end{pmatrix}$ (halve the $6xy$ coefficient!).
2. Eigenvalues: $\lambda^2 - \operatorname{tr}(A)\lambda + \det(A) = \lambda^2 - 0 - (16 + 9) = 0 \implies \lambda = \pm 5$.
3. On $x^2 + y^2 = 1$: $\max f = 5$, $\min f = -5$.
4. Answer: **A, B**.""",
        "standard": r"""1. **Method 1 (Eigenvalues via Lagrange multipliers):** The Lagrange condition $\nabla f = \lambda \nabla(x^2 + y^2)$ reads:
   $$\begin{cases} 8x + 6y = 2\lambda x \\ 6x - 8y = 2\lambda y \end{cases} \iff \begin{pmatrix} 4 & 3 \\ 3 & -4 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \lambda\begin{pmatrix} x \\ y \end{pmatrix}.$$
2. Taking the dot product with $(x, y)$ on $x^2 + y^2 = 1$ gives $f(x, y) = \lambda(x^2 + y^2) = \lambda$! So the critical values of $f$ are literally the eigenvalues of $A = \begin{pmatrix} 4 & 3 \\ 3 & -4 \end{pmatrix}$.
3. Compute the characteristic polynomial:
   $$\det(A - \lambda I) = (4 - \lambda)(-4 - \lambda) - 3^2 = \lambda^2 - 16 - 9 = \lambda^2 - 25 = 0 \implies \lambda = \pm 5.$$
4. Hence the global maximum is $5$ (**A** true) and the global minimum is $-5$ (**B** true).""",
        "alt": [
            r"**Polar double-angle shortcut:** Put $x = \cos\theta, y = \sin\theta$. Then $f = 4(\cos^2\theta - \sin^2\theta) + 3(2\sin\theta\cos\theta) = 4\cos 2\theta + 3\sin 2\theta$, whose range is $[-\sqrt{4^2+3^2}, +\sqrt{4^2+3^2}] = [-5, 5]$!""",
        ],
        "mistake": r"""- **What goes wrong:** Writing $6$ instead of $3$ in the off-diagonal entry of the symmetric matrix $A$, giving $\pm\sqrt{52}$ (or guessing $6$ from the $xy$ coefficient, Options **C, D**).
- **How to avoid it:** Always cross-check with polar double-angle: $a\cos 2\theta + b\sin 2\theta \in [-\sqrt{a^2 + b^2}, +\sqrt{a^2 + b^2}]$!""",
    },
    105: {
        "fast": r"""1. Eliminate $x^2 = 25 - y^2$, remembering the **restricted domain** $x^2 \ge 0 \implies y \in [-5, 5]$!
2. $g(y) = 25 - y^2 - 8y = 41 - (y + 4)^2$ on $[-5, 5]$.
3. Max $M = g(-4) = 41$ (vertex inside $[-5, 5]$).
4. Min $m = g(5) = 25 - 25 - 40 = -40$ (endpoint $y = 5$, where $x = 0$!).
5. Answer: $|M| + |m| = 41 + 40 = \mathbf{81}$.""",
        "standard": r"""1. From the constraint $x^2 + y^2 = 25$, write $x^2 = 25 - y^2$. Since $x^2 \ge 0$, the remaining variable $y$ is strictly restricted to $[-5, 5]$.
2. Substitute into $f(x, y) = x^2 - 8y$:
   $$g(y) = 25 - y^2 - 8y = 41 - (y^2 + 8y + 16) = 41 - (y + 4)^2, \qquad y \in [-5, 5].$$
3. Evaluate at the vertex and both endpoints of $[-5, 5]$:
   - Vertex $y = -4 \in [-5, 5]$ (where $x = \pm 3$): $g(-4) = 41$.
   - Left endpoint $y = -5$ (where $x = 0$): $g(-5) = 41 - 1 = 40$.
   - Right endpoint $y = 5$ (where $x = 0$): $g(5) = 41 - 81 = -40$.
4. Thus global max $M = 41$ and global min $m = -40$.
5. Compute $|M| + |m| = |41| + |-40| = 41 + 40 = 81$.""",
        "alt": [
            r"**Lagrange multipliers:** $2x = 2\lambda x \implies x = 0$ (gives $(0, \pm 5) \mapsto \mp 40$) **OR** $\lambda = 1$ (then $-8 = 2y \implies y = -4, x = \pm 3 \mapsto 41$). Comparing $\{41, 40, -40\}$ gives $M = 41, m = -40$!""",
        ],
        "mistake": r"""- **What goes wrong:** Dropping the $x = 0$ branch (missing endpoint $y = 5$, where $m = -40$ occurs!), or computing $M + m = 1$ instead of $|M| + |m| = 81$.
- **How to avoid it:** Always underline $|M| + |m|$ and check both endpoints $y = \pm R$ after eliminating $x^2$.""",
    },
    106: {
        "fast": r"""1. From $x^2 - y^2 = 1$, $y^2 = x^2 - 1 \ge 0 \implies$ **restricted domain $|x| \ge 1$**.
2. Substitute: $g(x) = x^2 - 2x + 2(x^2 - 1) = 3x^2 - 2x - 2$.
   - **(A) True:** Vertex $x = \frac{1}{3}$ fails $|x| \ge 1$ (infeasible!).
   - **(B) True:** Compare endpoints: $g(1) = -1 < 3 = g(-1)$, and $g(\pm\infty) = +\infty \implies$ global min $-1$ at $(1, 0)$.
   - **(C) True:** At $(1, 0)$, $\nabla f = (0, 0)$ and $\nabla g = (2, 0)$, so $\nabla f = 0\cdot\nabla g$ ($\lambda = 0$!).
   - **(D) False:** $g(x) \to +\infty$ as $|x|\to\infty$ (no global max).
3. Answer: **A, B, C**.""",
        "standard": r"""1. Rewrite the hyperbola constraint as $y^2 = x^2 - 1$. Because $y^2 \ge 0$, the allowed domain of $x$ is $(-\infty, -1] \cup [1, \infty)$ (i.e. $|x| \ge 1$).
2. Substitute $y^2 = x^2 - 1$ into $f(x, y) = x^2 - 2x + 2y^2$:
   $$g(x) = x^2 - 2x + 2(x^2 - 1) = 3x^2 - 2x - 2.$$
3. Check **(A)**: $g'(x) = 6x - 2 = 0 \implies x = \frac{1}{3}$. Because $\left|\frac{1}{3}\right| < 1$, this vertex is **infeasible** ($y^2 = -\frac{8}{9} < 0$). (**A** is true.)
4. Check **(B)**: On $x \ge 1$, $g'(x) = 6x - 2 > 0$ (strictly increasing, min at $x = 1$: $g(1) = 3 - 2 - 2 = -1$). On $x \le -1$, $g'(x) = 6x - 2 < 0$ (strictly decreasing, min at $x = -1$: $g(-1) = 3 + 2 - 2 = 3$). Thus the global minimum is $-1$ at $(1, 0)$. (**B** is true.)
5. Check **(C)**: Compute gradients at $(1, 0)$: $\nabla f(x, y) = (2x - 2, 4y) \implies \nabla f(1, 0) = (0, 0)$; $\nabla g(x, y) = (2x, -2y) \implies \nabla g(1, 0) = (2, 0)$. Clearly $(0, 0) = 0 \cdot (2, 0)$, so the Lagrange condition holds with $\lambda = 0$. (**C** is true.)
6. Check **(D)**: As $x \to \infty$ along the hyperbola, $g(x) = 3x^2 - 2x - 2 \to +\infty$, so there is no finite global maximum. (**D** is false.)""",
        "alt": [
            r"**Direct Lagrange check:** $2x - 2 = 2\lambda x$ and $4y = -2\lambda y \implies y = 0$ (gives $(\pm 1, 0)$ with $\lambda = 0$ at $(1,0)$) OR $\lambda = -2$ (gives $x = \frac{1}{3}$, which fails $x^2 - y^2 = 1$!).""",
        ],
        "mistake": r"""- **What goes wrong:** Using the infeasible vertex $x = \frac{1}{3}$ (getting $-\frac{7}{3}$), or falsely rejecting **C** because students assume a Lagrange multiplier $\lambda$ must be nonzero.
- **How to avoid it:** Always enforce $|x| \ge 1$ after substituting from a hyperbola, and remember $\lambda = 0$ simply means the constrained min happens to be an unconstrained CP!""",
    },
    107: {
        "fast": r"""1. Lagrange equations (Notes Pt 61): $\nabla f = (2x, 4y, 2z) = \lambda(1, 2, 2)$.
2. Solve in terms of $\lambda$: $x = \frac{\lambda}{2}$, $y = \frac{\lambda}{2}$, $z = \lambda$.
3. Substitute into $x + 2y + 2z = 14$: $\frac{\lambda}{2} + \lambda + 2\lambda = \frac{7\lambda}{2} = 14 \implies \lambda = 4$.
4. Point $(2, 2, 4) \implies f_{\min} = 2^2 + 2(2^2) + 4^2 = 4 + 8 + 16 = \mathbf{28}$.""",
        "standard": r"""1. Define $g(x, y, z) = x + 2y + 2z$. Compute gradients: $\nabla f = (2x, 4y, 2z)$ and $\nabla g = (1, 2, 2)$.
2. Set $\nabla f = \lambda \nabla g$:
   - $2x = \lambda \implies x = \frac{\lambda}{2}$.
   - $4y = 2\lambda \implies y = \frac{\lambda}{2}$.
   - $2z = 2\lambda \implies z = \lambda$.
3. Plug these into the plane constraint $x + 2y + 2z = 14$:
   $$\frac{\lambda}{2} + 2\left(\frac{\lambda}{2}\right) + 2(\lambda) = \frac{\lambda}{2} + \lambda + 2\lambda = \frac{7\lambda}{2} = 14 \implies \lambda = 4.$$
4. Recover the unique critical point: $(x, y, z) = \left(\frac{4}{2}, \frac{4}{2}, 4\right) = (2, 2, 4)$.
5. Confirm it is a global minimum: $f$ is a weighted squared distance from the origin, which is unbounded above on the plane (and strictly convex).
6. Evaluate $f(2, 2, 4) = 2^2 + 2(2)^2 + 4^2 = 4 + 8 + 16 = 28$.""",
        "alt": [
            r"**Cauchy-Schwarz shortcut (3 seconds!):** $(x + 2y + 2z)^2 = \bigl(x\cdot 1 + (\sqrt{2}y)\cdot\sqrt{2} + z\cdot 2\bigr)^2 \le (x^2 + 2y^2 + z^2)(1^2 + 2 + 4) = 7f \implies f \ge \frac{14^2}{7} = 28$!""",
        ],
        "mistake": r"""- **What goes wrong:** Writing $y = \lambda$ instead of $y = \frac{\lambda}{2}$ from $4y = 2\lambda$.
- **How to avoid it:** Cross-check the final answer with the 3-second Cauchy-Schwarz lower bound $\frac{d^2}{\sum c_i^2 / w_i}$!""",
    },
    108: {
        "fast": r"""1. Check if $(2, 1)$ lies inside or outside $x^2 + y^2 = 20$: $2^2 + 1^2 = 5 < 20$ (strictly inside!).
2. Closest point on a circle centered at $(0, 0)$ lies on the **positive** radial ray through $(2, 1)$:
   $$(a, b) = \sqrt{\frac{20}{5}}\,(2, 1) = 2(2, 1) = (4, 2).$$
3. Compute $a - b = 4 - 2 = \mathbf{2}$ (Option **A**).""",
        "standard": r"""1. Minimize squared distance $f(x, y) = (x - 2)^2 + (y - 1)^2$ subject to $g(x, y) = x^2 + y^2 = 20$.
2. Apply Lagrange multipliers $\nabla f = \lambda \nabla g$:
   $$2(x - 2) = 2\lambda x, \qquad 2(y - 1) = 2\lambda y \implies (1 - \lambda)x = 2, \quad (1 - \lambda)y = 1.$$
3. Clearly $1 - \lambda \neq 0$, so $(x, y) = t(2, 1)$ for some scalar $t = \frac{1}{1-\lambda} \neq 0$.
4. Substitute into $x^2 + y^2 = 20$: $t^2(2^2 + 1^2) = 5t^2 = 20 \implies t^2 = 4 \implies t = \pm 2$.
5. Compare squared distances at both points:
   - **$t = +2$, $(4, 2)$:** $f(4, 2) = (4 - 2)^2 + (2 - 1)^2 = 4 + 1 = 5$ (**minimum!**).
   - **$t = -2$, $(-4, -2)$:** $f(-4, -2) = (-6)^2 + (-3)^2 = 45$ (**maximum!**).
6. Thus $(a, b) = (4, 2)$, giving $a - b = 4 - 2 = 2$ (**A**).""",
        "alt": [
            r"**Direct expansion shortcut:** On $x^2 + y^2 = 20$, $f = 20 + 5 - 2(2x + y) = 25 - 2(2x + y)$. Minimizing $f$ is identical to **maximizing** $2x + y$, achieved in the direction of $(2, 1)$, i.e. $(4, 2)$!""",
        ],
        "mistake": r"""- **What goes wrong:** Choosing the antipodal maximizer $(-4, -2)$ (getting $a - b = -2$, Option **B**), or normalizing $(2, 1)$ to $\frac{2}{\sqrt{5}}, \frac{1}{\sqrt{5}}$ without scaling by radius $\sqrt{20}$.
- **How to avoid it:** Always compare $f$ at **both** radial points $+tP$ and $-tP$ — it takes 3 seconds and prevents sign errors.""",
    },
}
