# Expanded multiline solutions for Q1–Q28 (Modules A & B).

PROBLEMS = {
    1: {
        "fast": r"""1. Expand numerator one order past cancellation:
   $$\tan x - \sin x = \left(x + \frac{x^3}{3}\right) - \left(x - \frac{x^3}{6}\right) + O(x^5) = \frac{x^3}{2} + O(x^5).$$
2. Replace the whole denominator factors by standard equivalents:
   $$x(1 - \cos 2x) \sim x \cdot \frac{(2x)^2}{2} = 2x^3.$$
3. Take the ratio of leading coefficients: $\dfrac{1/2}{2} = \dfrac{1}{4}$ (Option **B**).""",
        "standard": r"""1. Identify the form as $x \to 0$: both $\tan 0 - \sin 0 = 0$ and $0(1 - \cos 0) = 0$, so this is a $\frac{0}{0}$ indeterminate form.
2. Recall the Maclaurin series valid near $x = 0$:
   - $\tan x = x + \frac{x^3}{3} + \frac{2x^5}{15} + \cdots$
   - $\sin x = x - \frac{x^3}{6} + \frac{x^5}{120} - \cdots$
   - $1 - \cos(2x) = 2x^2 - \frac{2x^4}{3} + \cdots$
3. Subtract the numerator series carefully:
   $$\tan x - \sin x = \left(\frac{1}{3} + \frac{1}{6}\right)x^3 + O(x^5) = \frac{x^3}{2} + O(x^5).$$
4. Expand the denominator: $x(1 - \cos 2x) = 2x^3 + O(x^5)$.
5. Divide numerator and denominator by $x^3$:
   $$\lim_{x \to 0} \frac{\frac{1}{2} + O(x^2)}{2 + O(x^2)} = \frac{1}{4}.$$""",
        "alt": [
            r"**Factor + trig identity:** Rewrite $\tan x - \sin x = \tan x(1 - \cos x) = \tan x \cdot 2\sin^2(x/2)$ and $1 - \cos 2x = 2\sin^2 x$, then apply standard limits $\frac{\sin u}{u} \to 1$.",
            r"**L'Hospital's rule:** Differentiate top and bottom repeatedly until the $x^3$ power clears (slower than series/factoring, easy to slip on the product rule).",
        ],
        "mistake": r"""- **What goes wrong:** Substituting $\tan x \sim x$ and $\sin x \sim x$ inside the difference gives $x - x = 0$ (Option **A**), because the linear terms cancel completely.
- **How to avoid it:** Never apply equivalents inside sums or differences; always expand at least one order past the cancellation, or factor out $\tan x$ first.""",
    },
    2: {
        "fast": r"""1. Expand numerator to $x^3$: $e^{2x} - 1 = 2x + 2x^2 + \frac{4}{3}x^3 + O(x^4)$.
2. Denominator behaves like $x^2 \sin x \sim x^3$.
3. For a finite limit, kill the $x$ and $x^2$ terms: $\alpha = 2$, $\beta = 2$.
4. The remaining ratio gives $\gamma = \frac{4}{3}$, so $\alpha + \beta + \gamma = 2 + 2 + \frac{4}{3} = \frac{16}{3} \approx \mathbf{5.33}$.""",
        "standard": r"""1. Use the Maclaurin expansion $e^u = 1 + u + \frac{u^2}{2!} + \frac{u^3}{3!} + \cdots$ with $u = 2x$:
   $$e^{2x} - 1 = 2x + \frac{4x^2}{2} + \frac{8x^3}{6} + O(x^4) = 2x + 2x^2 + \frac{4}{3}x^3 + O(x^4).$$
2. Substitute into the numerator:
   $$(2 - \alpha)x + (2 - \beta)x^2 + \frac{4}{3}x^3 + O(x^4).$$
3. Rewrite the denominator as $x^3 \cdot \frac{\sin x}{x}$, noting $\lim_{x\to 0} \frac{\sin x}{x} = 1$.
4. If $2 - \alpha \neq 0$, the ratio behaves like $\frac{2-\alpha}{x^2} \to \pm\infty$; hence $\alpha = 2$.
5. With $\alpha = 2$, if $2 - \beta \neq 0$, the ratio behaves like $\frac{2-\beta}{x} \to \pm\infty$; hence $\beta = 2$.
6. With $\alpha = \beta = 2$, the limit simplifies to $\gamma = \lim_{x\to 0}\frac{\frac{4}{3} + O(x)}{\sin x/x} = \frac{4}{3}$.
7. Compute $\alpha + \beta + \gamma = 2 + 2 + \frac{4}{3} = \frac{16}{3} = 5.333\ldots \approx 5.33$.""",
        "alt": [
            r"**Repeated L'Hospital's rule:** Replace denominator $x^2\sin x$ with $x^3$, then enforce numerator $= 0$ after 0, 1, and 2 differentiations at $x=0$ to recover $\alpha$, $\beta$, and $\gamma$.",
        ],
        "mistake": r"""- **What goes wrong:** Dropping the factorials or powers of $2$ in $e^{2x}$ (writing $\beta = 1$ or $\gamma = \frac{2}{3}$ instead of $\beta = \frac{2^2}{2!} = 2$ and $\gamma = \frac{2^3}{3!} = \frac{4}{3}$).
- **How to avoid it:** Always write out $\frac{(2x)^k}{k!}$ explicitly before simplifying.""",
    },
    3: {
        "fast": r"""1. Spot $\infty - \infty$ with square roots $\implies$ multiply and divide by the conjugate sum.
2. Numerator simplifies to $(4x^2 + 6x + 1) - (4x^2 - 2x + 5) = 8x - 4$.
3. Divide top and bottom by $x$: dominant coefficients give $\dfrac{8}{\sqrt{4} + \sqrt{4}} = \dfrac{8}{4} = \mathbf{2}$.""",
        "standard": r"""1. As $x \to \infty$, both square roots tend to $+\infty$, giving an $\infty - \infty$ indeterminate form.
2. Rationalise using $(A - B) = \frac{A^2 - B^2}{A + B}$:
   $$\frac{(4x^2 + 6x + 1) - (4x^2 - 2x + 5)}{\sqrt{4x^2 + 6x + 1} + \sqrt{4x^2 - 2x + 5}} = \frac{8x - 4}{\sqrt{4x^2 + 6x + 1} + \sqrt{4x^2 - 2x + 5}}.$$
3. For $x > 0$, factor $x$ out of each square root ($\sqrt{x^2} = x$) and divide numerator and denominator by $x$:
   $$\frac{8 - \frac{4}{x}}{\sqrt{4 + \frac{6}{x} + \frac{1}{x^2}} + \sqrt{4 - \frac{2}{x} + \frac{5}{x^2}}}.$$
4. Let $x \to \infty$; all $\frac{1}{x}$ and $\frac{1}{x^2}$ terms vanish, leaving $\frac{8}{\sqrt{4} + \sqrt{4}} = \frac{8}{2 + 2} = 2$.""",
        "alt": [
            r"**Completing the square (mental shortcut):** $\sqrt{ax^2 + bx + c} = \sqrt{a}\!\left(x + \frac{b}{2a}\right) + O(1/x)$, so here the difference approaches $\frac{6 - (-2)}{2\sqrt{4}} = \frac{8}{4} = 2$.",
        ],
        "mistake": r"""- **What goes wrong:** Writing $\sqrt{4} + \sqrt{4} = 2$ (forgetting to take both square roots or forgetting there are two terms in the denominator sum).
- **How to avoid it:** Always write out $\sqrt{a} + \sqrt{a} = 2\sqrt{a}$ explicitly in the denominator; also note the sign check if a problem asks for $x \to -\infty$ (where $\sqrt{x^2} = -x$).""",
    },
    4: {
        "fast": r"""- **(I) False:** $\frac{f'(x)}{g'(x)} = 1 + \cos 2x$ oscillates as $x \to \infty$, so L'Hospital does not apply (even though $\frac{f}{g} \to 1$).
- **(II) True:** $\frac{p(x)}{q(x)} = x\sin\frac{1}{x} \to 0$, while $\frac{p'(x)}{q'(x)} = 2x\sin\frac{1}{x} - \cos\frac{1}{x}$ oscillates.
- **(III) True:** Combine fractions: $\frac{3x - (e^{3x}-1)}{3x(e^{3x}-1)} \sim \frac{-\frac{9}{2}x^2}{9x^2} = -\frac{1}{2}$.
- Answer: **C**.""",
        "standard": r"""1. **Check (I):** Rewrite $\frac{f(x)}{g(x)} = 1 + \frac{\sin x \cos x}{x}$. Since $|\sin x \cos x| \le \frac{1}{2}$, Squeeze gives $\lim_{x\to\infty}\frac{f(x)}{g(x)} = 1$. However, $f'(x) = 1 + \cos^2 x - \sin^2 x = 1 + \cos 2x$ and $g'(x) = 1$, so $\lim_{x\to\infty}\frac{f'(x)}{g'(x)}$ does not exist. Thus invoking L'Hospital's rule in (I) is false.
2. **Check (II):** For $x \neq 0$, $\frac{p(x)}{q(x)} = x\sin(1/x)$, which tends to $0$ by Squeeze ($|x\sin(1/x)| \le |x|$). Differentiating gives $p'(x) = 2x\sin(1/x) - \cos(1/x)$ and $q'(x) = 1$. As $x\to 0$, $2x\sin(1/x) \to 0$ while $\cos(1/x)$ oscillates between $-1$ and $1$, so $\lim_{x\to 0}\frac{p'(x)}{q'(x)}$ DNE. Hence (II) is true.
3. **Check (III):** Combine over a common denominator and expand $e^{3x} = 1 + 3x + \frac{9x^2}{2} + O(x^3)$:
   $$\frac{3x - (e^{3x}-1)}{3x(e^{3x}-1)} = \frac{-\frac{9}{2}x^2 + O(x^3)}{3x\bigl(3x + O(x^2)\bigr)} = \frac{-\frac{9}{2}x^2 + O(x^3)}{9x^2 + O(x^3)} \to -\frac{1}{2}.$$
   Hence (III) is true. Only (II) and (III) hold (**C**).""",
        "alt": [
            r"**For (III), L'Hospital twice:** Differentiate $\frac{3x - e^{3x} + 1}{3xe^{3x} - 3x}$ twice as a $0/0$ form to verify $-\frac{9}{18} = -\frac{1}{2}$.",
        ],
        "mistake": r"""- **What goes wrong:** Assuming the converse of L'Hospital's rule is true in (I), i.e. assuming $\lim f/g = L$ forces $\lim f'/g' = L$.
- **How to avoid it:** Memorize the direction: $\lim f'/g' = L \implies \lim f/g = L$, **not** the reverse. When $\lim f'/g'$ oscillates, switch to algebra or Squeeze.""",
    },
    5: {
        "fast": r"""1. Recognize the $1^\infty$ form and jump to $L = e^M$, where:
   $$M = \lim_{x \to \infty} x \cdot \frac{f(x) - 2\sin x}{2x^2} = \lim_{x \to \infty} \frac{f(x)}{2x} - \lim_{x \to \infty} \frac{\sin x}{x}.$$
2. By Squeeze, $\frac{\sin x}{x} \to 0$. By L'Hospital ($\infty/\infty$), $\lim_{x\to\infty}\frac{f(x)}{x} = \lim_{x\to\infty} f'(x) = 3$.
3. So $M = \frac{3}{2}$, giving $L = e^{3/2} \approx \mathbf{4.48}$.""",
        "standard": r"""1. Check the limit form: since $\lim_{x\to\infty} f'(x) = 3$, by L'Hospital's rule ($\infty/\infty$) applied to $\frac{f(x)}{x}$:
   $$\lim_{x\to\infty} \frac{f(x)}{x} = \lim_{x\to\infty} \frac{f'(x)}{1} = 3.$$
2. Therefore $\frac{f(x) - 2\sin x}{2x^2} = \frac{1}{2x}\!\left(\frac{f(x)}{x} - \frac{2\sin x}{x}\right) \to 0$, confirming the expression is a $1^\infty$ form.
3. Let $y = \left(1 + \frac{f(x)-2\sin x}{2x^2}\right)^x$ and take natural logs:
   $$\log y = x \log\!\left(1 + \frac{f(x)-2\sin x}{2x^2}\right) = \frac{\log(1 + u)}{u} \cdot \left(x u\right), \quad u = \frac{f(x)-2\sin x}{2x^2} \to 0.$$
4. Since $\frac{\log(1+u)}{u} \to 1$ as $u \to 0$, we get:
   $$M = \lim_{x\to\infty} x u = \frac{1}{2}\lim_{x\to\infty}\frac{f(x)}{x} - \lim_{x\to\infty}\frac{\sin x}{x} = \frac{3}{2} - 0 = \frac{3}{2}.$$
5. Exponentiate to undo the log: $L = e^{3/2} \approx 4.4817 \approx 4.48$.""",
        "alt": [
            r"**Direct LMVT check on $\frac{f(x)}{x}$:** Because $f'(x) \to 3$, for large $x$ we have $f(x) = 3x + o(x)$, which immediately reveals the exponent $\frac{3x}{2x} = \frac{3}{2}$.",
        ],
        "mistake": r"""- **What goes wrong:** Submitting $M = 1.5$ as the final NAT answer and forgetting to compute $e^M$.
- **How to avoid it:** Always write the 4-step box explicitly: (1) Name $y$, (2) Log, (3) Limit $= M$, (4) **Return $e^M$**.""",
    },
    6: {
        "fast": r"""1. For $L_1$ ($0^0$ form): $\log L_1 = \lim_{x\to 0^+} x\log(\sin x) = \lim_{x\to 0^+}\!\left[x\log x + x\log\frac{\sin x}{x}\right] = 0 + 0 = 0 \implies L_1 = 1$.
2. For $L_2$ ($\infty^0$ form): factor out dominant term $e^x$:
   $$(x^2 + e^x)^{1/x} = e\,(1 + x^2 e^{-x})^{1/x} \to e \cdot 1 = e.$$
3. Sum: $L_1 + L_2 = 1 + e$ (Option **C**).""",
        "standard": r"""1. **Evaluate $L_1 = \lim_{x\to 0^+}(\sin x)^x$:** This is a $0^0$ form. Set $y_1 = (\sin x)^x$, so $\log y_1 = x\log(\sin x)$.
2. Write $\sin x = x \cdot \frac{\sin x}{x}$ so $\log(\sin x) = \log x + \log\!\left(\frac{\sin x}{x}\right)$:
   $$\log y_1 = x\log x + x\log\!\left(\frac{\sin x}{x}\right).$$
3. By the growth rate rule (Notes Pt 9), $x\log x \to 0$ as $x \to 0^+$. Also $\frac{\sin x}{x} \to 1$, so $\log(\sin x/x) \to 0$ and $x\log(\sin x/x) \to 0$.
4. Thus $\log L_1 = 0 \implies L_1 = e^0 = 1$.
5. **Evaluate $L_2 = \lim_{x\to\infty}(x^2 + e^x)^{1/x}$:** Since $x^2 \ll e^x$ as $x\to\infty$, factor out $e^x$:
   $$(x^2 + e^x)^{1/x} = \bigl(e^x(1 + x^2 e^{-x})\bigr)^{1/x} = e \cdot (1 + x^2 e^{-x})^{1/x}.$$
6. Since $x^2 e^{-x} \to 0$ and $1/x \to 0$, $(1 + x^2 e^{-x})^{1/x} \to 1^0 = 1$, giving $L_2 = e$.
7. Hence $L_1 + L_2 = 1 + e$.""",
        "alt": [
            r"**Squeeze on $L_2$:** For all $x > 0$, $e^x < x^2 + e^x < 2e^x$ (for large $x$), so $e < (x^2+e^x)^{1/x} < 2^{1/x} e \to e$.",
            r"**L'Hospital on $L_1$:** Rewrite $x\log(\sin x) = \frac{\log(\sin x)}{1/x}$ ($\frac{-\infty}{\infty}$) and apply L'Hospital once to get $-x^2\cot x \to 0$.",
        ],
        "mistake": r"""- **What goes wrong:** Assuming $0^0 = 0$ (giving $L_1 = 0$ and sum $e$, Option **B**), or forgetting to undo the log in $L_2$ (getting $L_2 = 1$).
- **How to avoid it:** Always take $\log$ for $0^0$ and factor out the fastest-growing term for $\infty^0$ sums.""",
    },
    7: {
        "fast": r"""1. Check the floor term for large $x$: whenever $x > 5$, we have $0 < \frac{5}{x} < 1$.
2. Therefore $\left\lfloor \frac{5}{x} \right\rfloor = 0$ **identically** for all $x > 5$.
3. So $x^3 \log(1 + 0) = x^3 \cdot 0 = 0$ for every $x > 5$, giving $L = \mathbf{0}$ (Option **A**).""",
        "standard": r"""1. Recall the definition of the greatest integer function $\lfloor y \rfloor$: if $0 \le y < 1$, then $\lfloor y \rfloor = 0$.
2. As $x \to \infty$, we only care about sufficiently large $x$. Specifically, for every real $x > 5$:
   $$0 < \frac{5}{x} < 1 \implies \left\lfloor \frac{5}{x} \right\rfloor = 0.$$
3. Substitute this exact value into the expression (valid for all $x > 5$):
   $$x^3 \log\!\left(1 + \left\lfloor \frac{5}{x} \right\rfloor\right) = x^3 \log(1 + 0) = x^3 \cdot 0 = 0.$$
4. The limit of the constant function $0$ is $0$ — this is **not** an indeterminate $0 \cdot \infty$ form because one factor is identically zero near $\infty$.""",
        "alt": [
            r"**Graph / sequence check:** Plug in $x = 6, 10, 100, 10^6$; every single term evaluates to exact $0$.",
        ],
        "mistake": r"""- **What goes wrong:** Dropping the floor brackets and using $\log(1 + 5/x) \sim 5/x$, which yields $5x^2 \to \infty$ (Option **C**).
- **How to avoid it:** Whenever $\lfloor \cdot \rfloor$ appears in a limit, evaluate its exact integer value on a tail interval before applying any standard limit.""",
    },
    8: {
        "fast": r"""Apply the growth hierarchy $\log x \ll x^a \ll e^{px}$ ($a, p > 0$):
- **(A):** $\left(\frac{\log x}{x^{0.01}}\right)^{10} \to 0^{10} = 0$ (True).
- **(B):** $\left(x^{0.002}\log x\right)^5 \to 0^5 = 0$ as $x \to 0^+$ (True).
- **(C):** Any power $x^{50}$ divided by $e^{0.02x}$ goes to $0$ (True).
- **(D):** $e^{\lim x(1/x^2)} - 1 = e^0 - 1 = 0$ (True).
- Answer: **A, B, C, D**.""",
        "standard": r"""1. **(A) As $x \to \infty$:** Write $\frac{(\log x)^{10}}{x^{0.1}} = \left(\frac{\log x}{x^{0.01}}\right)^{10}$. By L'Hospital ($\infty/\infty$), $\frac{\log x}{x^{0.01}} \to \frac{1/x}{0.01 x^{-0.99}} = \frac{100}{x^{0.01}} \to 0$. Raising to power $10$ gives $0$.
2. **(B) As $x \to 0^+$:** Substitute $t = \frac{1}{x} \to +\infty$. Then $x^{0.01}(\log x)^5 = \frac{(-\log t)^5}{t^{0.01}} = -\left(\frac{\log t}{t^{0.002}}\right)^5 \to 0$ by the same rule.
3. **(C) As $x \to \infty$:** Write $\frac{x^{50}}{e^{0.02x}} = \left(\frac{x}{e^{0.0004x}}\right)^{50}$. Since $e^{px} > \frac{(px)^2}{2}$ for $x > 0$, the base is bounded by $\frac{2}{p^2 x} \to 0$, so the limit is $0$.
4. **(D) As $x \to \infty$:** For the $1^\infty$ term $(1 + 1/x^2)^x$, compute $M = \lim_{x\to\infty} x \cdot \frac{1}{x^2} = \lim_{x\to\infty}\frac{1}{x} = 0$. Hence the term tends to $e^0 = 1$, and subtracting $1$ gives $0$.""",
        "alt": [
            r"**Maclaurin lower bound for (C):** Since $e^u > \frac{u^{51}}{51!}$ for $u = 0.02x > 0$, $\frac{x^{50}}{e^{0.02x}} < \frac{51!}{(0.02)^{51} x} \to 0$ without needing 50 L'Hospital steps.",
        ],
        "mistake": r"""- **What goes wrong:** Being intimidated by large exponents ($10$ or $50$) and tiny coefficients ($0.01$ or $0.02$) and assuming (A), (B), or (C) diverges.
- **How to avoid it:** Always compare **type** of function first ($\log \ll \text{power} \ll \text{exponential}$); constants and exponents never overturn the hierarchy.""",
    },
    9: {
        "fast": r"""1. Spot the asymmetric difference quotient $n\bigl[f(a + p/n) - f(a - q/n)\bigr]$ with $a = 2, p = 4, q = 3$.
2. Shortcut: limit equals $(p + q)f'(a)$.
3. Compute $(4 + 3) \times 7 = 7 \times 7 = \mathbf{49}$.""",
        "standard": r"""1. Add and subtract $f(2)$ inside the brackets:
   $$n\left[f\!\left(2 + \frac{4}{n}\right) - f\!\left(2 - \frac{3}{n}\right)\right] = n\left[f\!\left(2 + \frac{4}{n}\right) - f(2)\right] - n\left[f\!\left(2 - \frac{3}{n}\right) - f(2)\right].$$
2. Multiply and divide the first term by $4$, and the second term by $-3$:
   $$4 \cdot \frac{f(2 + 4/n) - f(2)}{4/n} + 3 \cdot \frac{f(2 - 3/n) - f(2)}{-3/n}.$$
3. Since $f$ is differentiable at $x = 2$, both difference quotients converge to $f'(2)$ as $n \to \infty$ (as $h = 4/n \to 0$ and $h' = -3/n \to 0$).
4. Therefore the limit equals $4f'(2) + 3f'(2) = 7f'(2) = 7 \times 7 = 49$.""",
        "alt": [
            r"**Linear approximation (Taylor degree 1):** Write $f(2 + h) = f(2) + h f'(2) + o(h)$ for $h = 4/n$ and $h = -3/n$; the $f(2)$ cancels and $n(7/n)f'(2) \to 49$.",
            r"**Test function sanity check:** Plug in $f(x) = 7x$ (which satisfies $f'(2)=7$) to verify $n[(14 + 28/n) - (14 - 21/n)] = 49$ in 3 seconds!",
        ],
        "mistake": r"""- **What goes wrong:** Computing $(4 - 3)f'(2) = 7$ instead of $(4 + 3)f'(2) = 49$ because of the minus sign in $f(2 - 3/n)$.
- **How to avoid it:** Match the denominator sign to the shift inside $f$: $-f(2 - 3/n) + f(2) = +3 \cdot \frac{f(2-3/n)-f(2)}{-3/n}$.""",
    },
    10: {
        "fast": r"""1. Check $f(1) = 1^2\log 1 + \sin 0 = 0$, so $-8\sin 0 = -8f(1)$.
2. Rewrite as $\sum_{k=1}^8 k \cdot \frac{f(1+k/n)-f(1)}{k/n} \to f'(1)\sum_{k=1}^8 k = 36 f'(1)$.
3. Compute $f'(x) = 2x\log x + x + \cos(x-1) \implies f'(1) = 0 + 1 + 1 = 2$.
4. Answer: $36 \times 2 = \mathbf{72}$.""",
        "standard": r"""1. First observe that $f(1) = 1^2 \log(1) + \sin(1 - 1) = 0 + 0 = 0$, so subtracting $8\sin 0 = 0$ is identical to subtracting $8f(1)$.
2. Distribute $-8f(1)$ across the $8$ terms of the sum:
   $$n\sum_{k=1}^{8}\left[f\!\left(1 + \frac{k}{n}\right) - f(1)\right] = \sum_{k=1}^{8} k \cdot \frac{f(1 + k/n) - f(1)}{k/n}.$$
3. Since this is a **finite** sum of $8$ terms, take the limit term-by-term as $n \to \infty$. Because $f$ is differentiable at $1$, each fraction approaches $f'(1)$:
   $$\lim = \left(\sum_{k=1}^{8} k\right) f'(1) = \frac{8 \times 9}{2} f'(1) = 36 f'(1).$$
4. Differentiate $f(x) = x^2\log x + \sin(x-1)$ using the product rule:
   $$f'(x) = 2x\log x + x^2\cdot\frac{1}{x} + \cos(x-1) = 2x\log x + x + \cos(x-1).$$
5. Evaluate $f'(1) = 0 + 1 + 1 = 2$. Final value: $36 \times 2 = 72$.""",
        "alt": [
            r"**Direct Maclaurin substitution:** With $t = k/n$, $(1+t)^2\log(1+t) + \sin t \sim 1\cdot t + t = 2t$, so $n\sum_{k=1}^8 \frac{2k}{n} = 2\cdot 36 = 72$.",
        ],
        "mistake": r"""- **What goes wrong:** Confusing this fixed-$8$-term sum with a Riemann sum, or dropping the $x$ term from differentiating $x^2\log x$ (getting $f'(1) = 1$ and answer $36$).
- **How to avoid it:** Always check whether the upper limit of $\sum$ is a **constant** (derivative limit) or $n$ (Riemann sum).""",
    },
    11: {
        "fast": r"""1. Hold $x$ fixed and differentiate w.r.t. $h$ at $h = 0$:
   $$g(x) = \left.\frac{d}{dh}\!\left[(x+h)\cos\!\left(\frac{1}{x}+h\right)\right]\right|_{h=0} = \cos\frac{1}{x} - x\sin\frac{1}{x}.$$
2. Check options: $g(1/\pi) = -1$ (A true), $g(2/\pi) = -2/\pi$ (B true), $g(-1/\pi) = -1$ (C true).
3. As $x\to 0$, $\cos(1/x)$ oscillates while $x\sin(1/x)\to 0$, so $g$ is NOT continuous at $0$ (**D** is NOT true).""",
        "standard": r"""1. Look closely at the argument inside $\cos$: it is $\frac{1}{x} + h$, **not** $\frac{1}{x + h}$.
2. Define $\phi(h) = (x + h)\cos\!\left(\frac{1}{x} + h\right)$ for fixed $x \neq 0$. The given limit is literally $\phi'(0)$.
3. Differentiate $\phi(h)$ with respect to $h$ using the product rule:
   $$\phi'(h) = 1 \cdot \cos\!\left(\frac{1}{x} + h\right) - (x + h)\sin\!\left(\frac{1}{x} + h\right).$$
4. Set $h = 0$: $g(x) = \cos\frac{1}{x} - x\sin\frac{1}{x}$ for $x \neq 0$, and $g(0) = 0$.
5. Evaluate the three option values:
   - $g(1/\pi) = \cos\pi - \frac{1}{\pi}\sin\pi = -1 - 0 = -1$ (A is true).
   - $g(2/\pi) = \cos(\pi/2) - \frac{2}{\pi}\sin(\pi/2) = 0 - \frac{2}{\pi} = -\frac{2}{\pi}$ (B is true).
   - $g(-1/\pi) = \cos(-\pi) + \frac{1}{\pi}\sin(-\pi) = -1 + 0 = -1$ (C is true).
6. Check continuity at $x = 0$: $x\sin(1/x) \to 0$, while $\cos(1/x)$ oscillates between $-1$ and $1$ (e.g., $x_n = \frac{1}{2n\pi} \to 0$ gives $g(x_n) = 1 \neq 0 = g(0)$). Hence **D** is NOT true.""",
        "alt": [
            r"**Direct subtraction with trig identity:** Expand $\cos(1/x + h) = \cos(1/x)\cos h - \sin(1/x)\sin h$ and use $\frac{\cos h - 1}{h} \to 0, \frac{\sin h}{h} \to 1$.",
        ],
        "mistake": r"""- **What goes wrong:** Misreading $\frac{1}{x} + h$ as $\frac{1}{x+h}$ and computing $\frac{d}{dx}\bigl(x\cos\frac{1}{x}\bigr) = \cos\frac{1}{x} + \frac{1}{x}\sin\frac{1}{x}$ (which flips the value at $x = \pm 2/\pi$).
- **How to avoid it:** Always circle where $h$ sits inside every limit definition of a derivative before differentiating!""",
    },
    12: {
        "fast": r"""1. Notice $f$ is continuous everywhere with $f(0) = 2$.
2. Apply L'Hospital ($0/0$) + Leibniz rule on the integral limits:
   $$\lim_{x\to 0}\frac{3x^2 f(x^3) - 2x f(x^2)}{2x} = \lim_{x\to 0}\left(\frac{3}{2}x f(x^3) - f(x^2)\right).$$
3. Plug in $x = 0$: $0 - f(0) = \mathbf{-2}$ (Option **A**).""",
        "standard": r"""1. Check continuity of $f$: $\lim_{t\to 0}\frac{e^{2t}-1}{t} = 2 = f(0)$, so $f$ is continuous on all of $\mathbb{R}$.
2. As $x \to 0$, both $\int_{x^2}^{x^3} f(t)\,dt \to \int_0^0 f = 0$ and $x^2 \to 0$, giving a $\frac{0}{0}$ form.
3. Differentiate the numerator using the Fundamental Theorem of Calculus (Leibniz rule):
   $$\frac{d}{dx}\int_{x^2}^{x^3} f(t)\,dt = f(x^3)\cdot(3x^2) - f(x^2)\cdot(2x).$$
4. Differentiate the denominator: $\frac{d}{dx}(x^2) = 2x$ (nonzero for $x \neq 0$).
5. Divide and simplify:
   $$\lim_{x\to 0}\frac{3x^2 f(x^3) - 2x f(x^2)}{2x} = \lim_{x\to 0}\left(\frac{3}{2}x f(x^3) - f(x^2)\right) = 0 \cdot 2 - 2 = -2.$$""",
        "alt": [
            r"**Integral Mean Value Theorem:** Write $\int_{x^2}^{x^3} f(t)\,dt = f(c_x)(x^3 - x^2)$ with $c_x$ between $x^2$ and $x^3$; dividing by $x^2$ gives $f(c_x)(x - 1) \to f(0)(-1) = -2$.",
        ],
        "mistake": r"""- **What goes wrong:** Forgetting the minus sign on the lower limit $x^2$ (getting $+2$), or assuming the upper limit $x^3$ gives $0$ (ignoring that for $|x| < 1$, $x^2 \gg |x^3|$).
- **How to avoid it:** Always write $f(\text{upper})(\text{upper})' - f(\text{lower})(\text{lower})'$ explicitly — never drop the lower term.""",
    },
    13: {
        "fast": r"""1. Equate LHL and RHL at $x = 2$: $2k^2 + 1 = 6 - k \implies 2k^2 + k - 5 = 0$.
2. Check discriminant: $\Delta = 1^2 - 4(2)(-5) = 41 > 0$ (both roots are real!).
3. By Vieta's formula, sum of real roots $= -\dfrac{1}{2} = \mathbf{-0.5}$.""",
        "standard": r"""1. A finite two-sided limit $\lim_{x\to 2} f(x)$ exists if and only if $\lim_{x\to 2^-} f(x) = \lim_{x\to 2^+} f(x)$.
2. Compute the left-hand limit (using $x < 2$ formula): $\text{LHL} = \lim_{x\to 2^-}(k^2 x + 1) = 2k^2 + 1$.
3. Compute the right-hand limit (using $x > 2$ formula): $\text{RHL} = \lim_{x\to 2^+}(3x - k) = 6 - k$.
4. Equate them: $2k^2 + 1 = 6 - k \implies 2k^2 + k - 5 = 0$.
5. Solve using the quadratic formula to verify both roots are real: $k = \frac{-1 \pm \sqrt{41}}{4}$. Since $41 > 0$, both are real.
6. Their sum is $\frac{-1 + \sqrt{41}}{4} + \frac{-1 - \sqrt{41}}{4} = -\frac{2}{4} = -0.5$.""",
        "alt": [
            r"**Vieta's shortcut:** After confirming $\Delta = 41 > 0$, skip computing $\sqrt{41}$ and read off $-b/a = -1/2$.",
        ],
        "mistake": r"""- **What goes wrong:** Skipping the discriminant check $\Delta > 0$ (if $\Delta < 0$, the sum of real roots wouldn't even apply) or slipping the sign to $+0.5$.
- **How to avoid it:** Always verify $\Delta \ge 0$ before using Vieta's sum formula for "sum of real values".""",
    },
    14: {
        "fast": r"""1. Substitute $y = 1/x$, so $x\lfloor 7/x \rfloor = \frac{\lfloor 7y \rfloor}{y}$.
2. Start from $7y - 1 < \lfloor 7y \rfloor \le 7y$.
3. Dividing by $y$ gives bounds $7 - \frac{1}{y}$ and $7$ (signs flip for $y < 0$, but both bounds still approach $7$).
4. By Sandwich Theorem, both LHL and RHL equal $\mathbf{7}$ (Option **B**).""",
        "standard": r"""1. Let $y = \frac{1}{x}$. Then $x \to 0^+$ corresponds to $y \to +\infty$, and $x \to 0^-$ corresponds to $y \to -\infty$.
2. The expression becomes $\frac{\lfloor 7y \rfloor}{y}$.
3. By definition of the greatest integer function, $\lfloor 7y \rfloor \le 7y < \lfloor 7y \rfloor + 1$, which rearranges to:
   $$7y - 1 < \lfloor 7y \rfloor \le 7y.$$
4. **Right-hand limit ($y > 0$):** Dividing by $y > 0$ preserves inequalities:
   $$7 - \frac{1}{y} < \frac{\lfloor 7y \rfloor}{y} \le 7.$$
   As $y \to +\infty$, $7 - \frac{1}{y} \to 7$, so by Sandwich Theorem, RHL $= 7$.
5. **Left-hand limit ($y < 0$):** Dividing by $y < 0$ reverses inequalities:
   $$7 \le \frac{\lfloor 7y \rfloor}{y} < 7 - \frac{1}{y}.$$
   As $y \to -\infty$, $7 - \frac{1}{y} \to 7$, so LHL $= 7$.
6. Since LHL = RHL = $7$, the limit equals $7$.""",
        "alt": [
            r"**Fractional-part rewrite:** Write $\lfloor 7/x \rfloor = \frac{7}{x} - \left\{\frac{7}{x}\right\}$, so $x\lfloor 7/x \rfloor = 7 - x\left\{\frac{7}{x}\right\} \to 7 - 0 = 7$ since $0 \le \{7/x\} < 1$ is bounded!",
        ],
        "mistake": r"""- **What goes wrong:** Assuming the sign flip at $x < 0$ gives LHL $= -7 \neq 7$ (picking DNE, Option **D**).
- **How to avoid it:** Use the fractional-part trick $x\lfloor 7/x\rfloor = 7 - x\{7/x\}$ — the boundedness of $\{7/x\}$ makes it instantly clear there is no jump.""",
    },
    15: {
        "fast": r"""1. For $x \neq 0$ near $0$: $0 < \frac{\sin x}{x} < 1$ and $\frac{\tan x}{x} > 1$ (and $< 2$).
2. Therefore: $f_{2n}(x) = \lfloor \sin x/x \rfloor = 0$, $f_{2n-1}(x) = \lfloor \tan x/x \rfloor = 1$, and $g(x) = \{\sin x/x\} = \frac{\sin x}{x} \to 1$.
3. Sum from $k = 1$ to $40$ has $20$ odd terms ($1$) and $20$ even terms ($0$).
4. Limit $= 20(1) + 20(0) + 10(1) = \mathbf{30}$.""",
        "standard": r"""1. Recall the geometric inequality for $x \in (0, \pi/2)$: $\sin x < x < \tan x$. Dividing by $x > 0$ gives:
   $$\cos x < \frac{\sin x}{x} < 1 < \frac{\tan x}{x}.$$
2. Since $\frac{\sin x}{x}$ and $\frac{\tan x}{x}$ are both **even** functions, these exact inequalities also hold for $x \in (-\pi/2, 0)$.
3. As $x \to 0$ ($x \neq 0$), $\frac{\sin x}{x} \to 1$ from **below**, so for all sufficiently small $x \neq 0$:
   $$0 < \frac{\sin x}{x} < 1 \implies \left\lfloor \frac{\sin x}{x} \right\rfloor = 0, \quad \left\{\frac{\sin x}{x}\right\} = \frac{\sin x}{x} - 0 = \frac{\sin x}{x}.$$
4. Similarly, $\frac{\tan x}{x} \to 1$ from **above**, so near $0$ ($x \neq 0$):
   $$1 < \frac{\tan x}{x} < 2 \implies \left\lfloor \frac{\tan x}{x} \right\rfloor = 1.$$
5. In $\sum_{k=1}^{40} f_k(x)$, there are $20$ even indices ($f_{2n}(x) = 0$) and $20$ odd indices ($f_{2n-1}(x) = 1$). Note the defined values at $x = 0$ are irrelevant to the limit!
6. Take $x \to 0$: $20(0) + 20(1) + 10 \lim_{x\to 0}\frac{\sin x}{x} = 0 + 20 + 10 = 30$.""",
        "alt": [
            r"**Maclaurin sanity check:** $\frac{\sin x}{x} = 1 - \frac{x^2}{6} + \cdots < 1$ and $\frac{\tan x}{x} = 1 + \frac{x^2}{3} + \cdots > 1$ for small $x \neq 0$ — instantly gives floors $0$ and $1$.",
        ],
        "mistake": r"""- **What goes wrong:** Plugging in $x = 0$ directly (using $f_{2n}(0) = 1, f_{2n-1}(0) = 0, g(0) = 0$ to get $20$), or assuming $\lfloor \lim \frac{\sin x}{x} \rfloor = \lim \lfloor \frac{\sin x}{x} \rfloor$.
- **How to avoid it:** $\lfloor \cdot \rfloor$ is **discontinuous at $1$**, so never swap $\lim$ and $\lfloor \cdot \rfloor$ — always check whether the inside approaches $1^-$ or $1^+$.""",
    },
    16: {
        "fast": r"""- **(A) True:** $e^{1/x} \to +\infty$ as $x\to 0^+$ (RHL $= 0$) and $e^{1/x}\to 0$ as $x\to 0^-$ (LHL $= 1$) $\implies$ DNE.
- **(B) True:** $0 < \frac{1}{1+e^{1/x}} < 1$ is bounded, times $x \to 0$ gives $0$ by Squeeze.
- **(C) False:** $\frac{\sin x}{x} \to 1$ (NOT $0$!), so $\frac{\sin x}{x}\cos(\pi/x)$ still oscillates.
- **(D) True:** $x^2\lfloor 1/x \rfloor = x \cdot (x\lfloor 1/x \rfloor) \to 0 \cdot 1 = 0$.
- Answer: **A, B, D**.""",
        "standard": r"""1. **(A):** Check one-sided limits of $\frac{1}{1 + e^{1/x}}$ at $0$.
   - As $x \to 0^+$, $\frac{1}{x} \to +\infty \implies e^{1/x} \to +\infty \implies$ RHL $= 0$.
   - As $x \to 0^-$, $\frac{1}{x} \to -\infty \implies e^{1/x} \to 0 \implies$ LHL $= \frac{1}{1 + 0} = 1$.
   Since $0 \neq 1$, the limit DNE. (**A** is true.)
2. **(B):** For every $x \neq 0$, $e^{1/x} > 0$, so $0 < \frac{1}{1+e^{1/x}} < 1$. Hence $\left|\frac{x}{1+e^{1/x}}\right| \le |x| \to 0$, so by Squeeze Theorem the limit is $0$. (**B** is true.)
3. **(C):** Take $x_n = \frac{1}{2n} \to 0$ (gives $\cos(2n\pi) = 1$) and $y_n = \frac{1}{2n+1} \to 0$ (gives $\cos((2n+1)\pi) = -1$). Since $\lim_{x\to 0}\frac{\sin x}{x} = 1$, the product approaches $+1$ along $\{x_n\}$ and $-1$ along $\{y_n\}$, so it DNE (not $0$). (**C** is false.)
4. **(D):** Write $x^2\lfloor 1/x \rfloor = x \cdot (x\lfloor 1/x \rfloor)$. Since $x \to 0$ and $x\lfloor 1/x \rfloor \to 1$, the product limit is $0 \cdot 1 = 0$. (**D** is true.)""",
        "alt": [
            r"**For (D), direct Squeeze:** From $\frac{1}{x} - 1 < \lfloor 1/x \rfloor \le \frac{1}{x}$, multiply by $x^2 > 0$ (no sign flip needed!) to trap between $x - x^2$ and $x$, both $\to 0$.",
        ],
        "mistake": r"""- **What goes wrong:** Skimming (C) and seeing $\sin x$ next to $\cos(\pi/x)$, forgetting the $\frac{1}{x}$ denominator that turns $\sin x$ into $\frac{\sin x}{x} \to 1$.
- **How to avoid it:** Before applying `bounded × (→ 0) = 0`, verify the second factor actually approaches $0$, not $1$.""",
    },
    17: {
        "fast": r"""- At $x = 3$: $\cos(\pi x) \to -1$, while $\lfloor x^2 \rfloor$ jumps from $8$ (LHL) to $9$ (RHL).
- So $f$ has LHL $= 7$, RHL $= 8$ (**A** false; **C** false since $g$ is continuous).
- $g(x) = \sin(\pi x/3)$ is continuous with $g(3) = 0$ (**B** true), killing the finite jump of $f$ in $f\cdot g$ (**D** true).
- Answer: **B, D**.""",
        "standard": r"""1. Evaluate one-sided limits of $f(x) = \cos(\pi x) + \lfloor x^2 \rfloor$ at $x = 3$:
   - As $x \to 3^-$, $x^2 \to 9^-$, so $\lfloor x^2 \rfloor = 8$, giving $\text{LHL}_f = \cos(3\pi) + 8 = -1 + 8 = 7$.
   - As $x \to 3^+$, $x^2 \to 9^+$, so $\lfloor x^2 \rfloor = 9$, giving $\text{RHL}_f = \cos(3\pi) + 9 = -1 + 9 = 8$.
   Since $7 \neq 8$, $f$ has a jump discontinuity at $x = 3$. (**A** is false.)
2. $g(x) = \sin(\pi x/3)$ is continuous on all of $\mathbb{R}$, with $g(3) = \sin\pi = 0$. (**B** is true.)
3. For $f + g$: $\text{LHL} = 7 + 0 = 7 \neq 8 = 8 + 0 = \text{RHL}$, so $f + g$ is discontinuous at $3$. (**C** is false.)
4. For $f \cdot g$: $\text{LHL} = 7 \cdot 0 = 0$, $\text{RHL} = 8 \cdot 0 = 0$, and $f(3)g(3) = 8 \cdot 0 = 0$. All three match, so $f \cdot g$ is continuous at $3$. (**D** is true.)""",
        "alt": [
            r"**Squeeze check on (D):** Near $x = 3$, $|f(x)| \le 10$ is bounded while $|g(x)| \to 0$, so $|f(x)g(x)| \le 10|g(x)| \to 0 = f(3)g(3)$.",
        ],
        "mistake": r"""- **What goes wrong:** Assuming the product of a discontinuous function and a continuous function must be discontinuous (skipping **D**).
- **How to avoid it:** Always compute LHL, RHL, and value for a product — a continuous factor that hits $0$ can kill any finite jump.""",
    },
    18: {
        "fast": r"""Check only points where $\cos(\pi x) \in \mathbb{Z}$ on $[-1, 1]$ (i.e., $x = -1, -\frac{1}{2}, 0, \frac{1}{2}, 1$):
- $x = \pm 1$ (endpoints): $\cos(\pi x) \in (-1, 0)$ just inside $[-1, 1]$, so $\lfloor \cos(\pi x) \rfloor = -1$ constantly $\implies$ **continuous**.
- $x = \pm \frac{1}{2}$: $\cos(\pi x)$ crosses $0$, floor jumps $-1 \leftrightarrow 0$ $\implies$ **discontinuous**.
- $x = 0$: $\lfloor \cos 0 \rfloor = 1$, but nearby $\lfloor \cos(\pi x) \rfloor = 0$ $\implies$ **removable discontinuity**.
- Discontinuity set: $\left\{-\frac{1}{2}, 0, \frac{1}{2}\right\}$ (Option **B**).""",
        "standard": r"""1. Note $\frac{x^2}{1+|x|}$ and $\frac{1}{1+|x|} > 0$ are continuous everywhere on $[-1, 1]$, so discontinuities can occur **only** where $\lfloor \cos(\pi x) \rfloor$ is discontinuous — i.e., where $\cos(\pi x)$ hits an integer ($-1, 0, 1$).
2. On $[-1, 1]$, the values of $\pi x$ span $[-\pi, \pi]$, so integer values of $\cos(\pi x)$ occur at $x \in \{-1, -\frac{1}{2}, 0, \frac{1}{2}, 1\}$.
3. Check each of the 5 points carefully:
   - **$x = -1$ (left endpoint, check RHL only):** For $x \in (-1, -\frac{1}{2})$, $-1 < \cos(\pi x) < 0$, so $\lfloor \cos(\pi x) \rfloor = -1 = \lfloor \cos(-\pi) \rfloor$. Thus RHL $= f(-1) = 0$: **continuous**.
   - **$x = -\frac{1}{2}$:** Just left of $-\frac{1}{2}$, $\cos(\pi x) < 0$ (floor $-1$); just right, $\cos(\pi x) > 0$ (floor $0$). Jump discontinuity: **discontinuous**.
   - **$x = 0$:** $f(0) = \frac{0 + 1}{1} = 1$. For $0 < |x| < \frac{1}{2}$, $0 < \cos(\pi x) < 1$ so floor is $0$, giving LHL = RHL = $\frac{0+0}{1} = 0 \neq 1$: **discontinuous** (removable).
   - **$x = \frac{1}{2}$:** Just left, $\cos(\pi x) > 0$ (floor $0$); just right, $\cos(\pi x) < 0$ (floor $-1$). Jump discontinuity: **discontinuous**.
   - **$x = 1$ (right endpoint, check LHL only):** For $x \in (\frac{1}{2}, 1)$, $-1 < \cos(\pi x) < 0$, so floor is identically $-1 = \lfloor \cos\pi \rfloor$. Thus LHL $= f(1) = 0$: **continuous**.
4. Therefore the exact discontinuity set is $\left\{-\frac{1}{2}, 0, \frac{1}{2}\right\}$.""",
        "alt": [
            r"**Local-extremum rule:** $\cos(\pi x)$ attains a **local min** of $-1$ at $\pm 1$ (continuous in floor) and a **local max** of $+1$ at $0$ (removable jump in floor).",
        ],
        "mistake": r"""- **What goes wrong:** Including the endpoints $-1, 1$ (Option **C**), or missing the removable discontinuity at $x = 0$ (where LHL = RHL = $0$ matches each other but not $f(0) = 1$).
- **How to avoid it:** Always compare $\text{LHL}$, $\text{RHL}$, and **$f(a)$** separately; at closed endpoints, check only the side inside the domain.""",
    },
    19: {
        "fast": r"""- **(A) True:** $\lim_{x\to 2}\frac{x^2-4}{x-2} = 4 \neq 5 = f(2)$ (removable discontinuity).
- **(B) False:** Dirichlet $\pm 1$ has $|f| \equiv 1$ continuous everywhere.
- **(C) True:** $\sin(\pi x) \to 0$ kills the jump of $\lfloor x \rfloor$ at every integer $n$.
- **(D) False:** $\operatorname{sgn}(x)|x| = x$ identically — continuous everywhere!
- Answer: **A, C**.""",
        "standard": r"""1. **(A):** For $x \neq 2$, $\frac{x^2 - 4}{x - 2} = \frac{(x-2)(x+2)}{x-2} = x + 2 \to 4$ as $x \to 2$. Since a finite limit exists ($4$) but differs from $f(2) = 5$, $x = 2$ is a removable discontinuity. (**A** is true.)
2. **(B):** Take $f(x) = 1$ for $x \in \mathbb{Q}$ and $f(x) = -1$ for $x \notin \mathbb{Q}$. Then $|f(x)| = 1$ is continuous everywhere, yet $f$ is discontinuous everywhere. (**B** is false.)
3. **(C):** At non-integers, both $\lfloor x \rfloor$ and $\sin(\pi x)$ are continuous. At any integer $n \in \mathbb{Z}$, $\text{LHL} = (n-1)\sin(n\pi) = 0$, $\text{RHL} = n\sin(n\pi) = 0$, and $f(n) = n\cdot 0 = 0$. So $f$ is continuous on all of $\mathbb{R}$. (**C** is true.)
4. **(D):** Evaluate piecewise: for $x < 0$, $(-1)(-x) = x$; for $x = 0$, $0\cdot 0 = 0$; for $x > 0$, $(1)(x) = x$. So $f(x) = x$ on all of $\mathbb{R}$, which is continuous (even smooth!) at $0$. (**D** is false.)""",
        "alt": [
            r"**For (B), simpler counterexample:** $f(x) = \operatorname{sgn}(x)$ with $f(0) = 1$ has $|f(x)| \equiv 1$ continuous at $0$ yet $f$ jumps at $0$.",
        ],
        "mistake": r"""- **What goes wrong:** Confusing $f$ continuous $\implies |f|$ continuous with its false converse in (B), or not simplifying $\operatorname{sgn}(x)|x|$ to $x$ in (D).
- **How to avoid it:** Always write out piecewise formulas for $\operatorname{sgn}(x)$ and $|x|$ explicitly for $x < 0, x = 0, x > 0$.""",
    },
    20: {
        "fast": r"""1. $Y = \max\{1, \min\{X, 4\}\}$ clamps $X \sim \operatorname{Exp}(1/2)$ to $[1, 4]$, creating point masses at $y = 1$ and $y = 4$.
2. Jump at $y = 1$: $P(X \le 1) = 1 - e^{-1/2} \approx 0.3935$.
3. Jump at $y = 4$: $P(X \ge 4) = e^{-2} \approx 0.1353$.
4. Total jump sum $= 1 - e^{-0.5} + e^{-2} \approx \mathbf{0.53}$.""",
        "standard": r"""1. Recall for $X \sim \operatorname{Exp}(\lambda)$ with rate $\lambda = \frac{1}{2}$, $F_X(x) = 1 - e^{-x/2}$ for $x \ge 0$ (and $0$ for $x < 0$).
2. Write the CDF $F_Y(y) = P(Y \le y)$ piecewise:
   - For $y < 1$: $Y \ge 1$ always, so $F_Y(y) = 0$.
   - For $1 \le y < 4$: $Y \le y \iff X \le y$, so $F_Y(y) = 1 - e^{-y/2}$.
   - For $y \ge 4$: $Y \le 4$ always, so $F_Y(y) = 1$.
3. Check the two boundary points where the formula switches:
   - At $y = 1$: $\text{LHL} = 0$, $F_Y(1) = \text{RHL} = 1 - e^{-1/2}$, so jump size $= 1 - e^{-0.5} \approx 0.39347$.
   - At $y = 4$: $\text{LHL} = 1 - e^{-2}$, $F_Y(4) = \text{RHL} = 1$, so jump size $= 1 - (1 - e^{-2}) = e^{-2} \approx 0.13534$.
4. Add both jumps: $0.39347 + 0.13534 = 0.52880 \approx 0.53$.""",
        "alt": [
            r"**Direct probability shortcut:** Sum of CDF jumps equals $P(Y \in \{1, 4\}) = 1 - P(1 < X < 4) = 1 - (e^{-1/2} - e^{-2}) = 1 - e^{-1/2} + e^{-2}$.",
        ],
        "mistake": r"""- **What goes wrong:** Forgetting the lower-censoring jump at $y = 1$ (computing only $e^{-2} \approx 0.14$), or using $F_X(4) = 1 - e^{-2}$ instead of the tail $P(X \ge 4) = e^{-2}$.
- **How to avoid it:** Always write $F_Y(y)$ piecewise first and remember CDF jumps equal $P(Y = c)$.""",
    },
    21: {
        "fast": r"""1. A $\mathbb{Q}/\mathbb{Q}^c$ split is continuous **exactly** where the two formulas agree (Notes Pt 18).
2. Solve $x^3 - 2x = 2x^2 - x - 2 \implies x^3 - 2x^2 - x + 2 = 0$.
3. Factor by grouping: $(x - 2)(x^2 - 1) = (x - 2)(x - 1)(x + 1) = 0$.
4. Distinct real roots: $-1, 1, 2 \implies$ exact count $= \mathbf{3}$.""",
        "standard": r"""1. Both $g(x) = x^3 - 2x$ and $h(x) = 2x^2 - x - 2$ are polynomials, hence continuous on all of $\mathbb{R}$.
2. Fix any $a \in \mathbb{R}$. Because $\mathbb{Q}$ and $\mathbb{R}\setminus\mathbb{Q}$ are both dense in $\mathbb{R}$, pick rational $r_n \to a$ and irrational $s_n \to a$.
3. Then $f(r_n) = g(r_n) \to g(a)$ and $f(s_n) = h(s_n) \to h(a)$. By the sequential criterion for continuity, $f$ is continuous at $a$ iff $g(a) = h(a)$ (and then both equal $f(a)$).
4. Solve $g(x) - h(x) = 0$:
   $$x^3 - 2x^2 - x + 2 = x^2(x - 2) - 1(x - 2) = (x - 2)(x - 1)(x + 1) = 0.$$
5. The roots are $x = -1, 1, 2$, all distinct and real. Thus $f$ is continuous at exactly $3$ points.""",
        "alt": [
            r"**Rational root theorem + discriminant:** Check $\pm 1, \pm 2$ to get $x = 1$ quickly, divide out $(x-1)$ to get $x^2 - x - 2 = (x-2)(x+1)$.",
        ],
        "mistake": r"""- **What goes wrong:** Assuming Dirichlet-type functions can be continuous at most at $0$ or $1$ point, or dropping a root when factoring.
- **How to avoid it:** Always count distinct **real** roots of $g(x) - h(x) = 0$ (and double-check by plugging $-1, 1, 2$ back into both $g$ and $h$).""",
    },
    22: {
        "fast": r"""1. Root-test limit: $\lim a_n^{1/n} = \frac{2}{3} < 1 \implies a_n \to 0$, so $f(0) = \frac{e^0 - 1}{\cos 0} = 0$.
2. Continuity at $0$: $|f(x)| = |x^2\sin(1/x^3)| \le x^2 \to 0 = f(0)$.
3. Differentiability at $0$: $\left|\frac{f(x) - 0}{x}\right| = |x\sin(1/x^3)| \le |x| \to 0 \implies f'(0) = 0$.
4. Answer: **A** (both continuous and differentiable at $0$).""",
        "standard": r"""1. **Find $f(0)$:** Since $a_n > 0$ and $\lim_{n\to\infty} a_n^{1/n} = \frac{2}{3} < 1$, for all sufficiently large $n$ we have $0 < a_n^{1/n} < \frac{3}{4}$, so $0 < a_n < \left(\frac{3}{4}\right)^n \to 0$.
2. By continuity of $e^t$ and $\cos t$ at $t = 0$:
   $$f(0) = \frac{e^0 - 1}{\cos 0} = \frac{1 - 1}{1} = 0.$$
3. **Continuity at $x = 0$:** For $x \neq 0$, $|\sin(1/x^3)| \le 1$, so $-x^2 \le f(x) \le x^2$. By Squeeze Theorem, $\lim_{x\to 0} f(x) = 0 = f(0)$.
4. **Differentiability at $x = 0$:** Check the difference quotient from first principles:
   $$\left|\frac{f(h) - f(0)}{h}\right| = \left|h\sin\!\left(\frac{1}{h^3}\right)\right| \le |h| \to 0 \quad (h \to 0).$$
   By Squeeze Theorem, $f'(0) = 0$ exists (finite). Thus **A** is true.""",
        "alt": [
            r"**Series convergence argument for $a_n \to 0$:** By Cauchy's root test, $\sum a_n$ converges, so its $n$-th term satisfies $a_n \to 0$.",
        ],
        "mistake": r"""- **What goes wrong:** Setting $\lim a_n = \frac{2}{3}$ (confusing $a_n^{1/n}$ with $a_n$) or assuming $\sin(1/x^3)$ breaks differentiability even though $x^2$ dominates $x$ for first differentiability.
- **How to avoid it:** Remember for $x^p\sin(1/x^q)$ at $0$: continuous iff $p > 0$, differentiable iff $p > 1$ (independent of $q > 0$!).""",
    },
    23: {
        "fast": r"""1. Rewrite $f_1(x) = \sqrt{2}\sin\!\left(\frac{1}{x} - \frac{\pi}{4}\right)$, which oscillates between $-\sqrt{2}$ and $+\sqrt{2}$ as $x\to 0$ $\implies$ **NOT continuous** at $0$.
2. Bound $f_2$: $|f_2(x)| \le \sqrt{2}\sqrt{|x|} \to 0 = f_2(0)$ by Squeeze $\implies$ **continuous** at $0$.
3. Answer: **D**.""",
        "standard": r"""1. Use the harmonic addition identity $\sin\theta - \cos\theta = \sqrt{2}\sin\!\left(\theta - \frac{\pi}{4}\right)$.
2. **Check $f_1$ at $0$:** Choose two sequences converging to $0$:
   - $x_n = \frac{1}{2n\pi + \pi/2} \to 0 \implies f_1(x_n) = 1 - 0 = 1$.
   - $y_n = \frac{1}{2n\pi} \to 0 \implies f_1(y_n) = 0 - 1 = -1$.
   Since $1 \neq -1$, $\lim_{x\to 0} f_1(x)$ does not exist, so $f_1$ is NOT continuous at $0$.
3. **Check $f_2$ at $0$:** For all $x \neq 0$, $|\sin(1/x) - \cos(1/x)| \le |\sin(1/x)| + |\cos(1/x)| \le 2$ (tighter: $\le \sqrt{2}$). Thus:
   $$-\sqrt{2}\sqrt{|x|} \le f_2(x) \le \sqrt{2}\sqrt{|x|}.$$
   Since both bounds tend to $0$ as $x \to 0$, Squeeze Theorem gives $\lim_{x\to 0} f_2(x) = 0 = f_2(0)$. Hence $f_2$ is continuous at $0$.""",
        "alt": [
            r"**Direct triangle inequality on $f_2$:** Skip the $\sqrt{2}$ identity and use $|\sin(1/x) - \cos(1/x)| \le 2$, so $|f_2(x)| \le 2\sqrt{|x|} \to 0$.",
        ],
        "mistake": r"""- **What goes wrong:** Assuming a fractional power like $\sqrt{|x|}$ is too weak to kill the oscillation of $\sin(1/x) - \cos(1/x)$.
- **How to avoid it:** Any positive power $|x|^p$ ($p > 0$) tends to $0$ and kills any bounded oscillation (though you need $p > 1$ for *differentiability*).""",
    },
    24: {
        "fast": r"""- **(A) True:** $f(x) \in \{1, -1\} \subset \mathbb{Q}$, so $(f \circ f)(x) = 1$ identically $\implies$ continuous everywhere.
- **(B) True:** $(f\cdot g)(x) = x^2$ on $\mathbb{Q}$ and $0$ on $\mathbb{Q}^c$; matches iff $x^2 = 0 \iff x = 0$.
- **(C) False:** $f + g$ tends to $1$ on $\mathbb{Q}$ and $-1$ on $\mathbb{Q}^c$ at $0$ (limit DNE).
- **(D) True:** $\left|\frac{g(x)-0}{x}\right| \le |x| \to 0 \implies g'(0) = 0$.
- Answer: **A, B, D**.""",
        "standard": r"""1. **(A) Check $f \circ f$:** For any $x \in \mathbb{R}$, either $f(x) = 1$ or $f(x) = -1$. Since both $1$ and $-1$ are rational, $f(f(x)) = 1$ for every $x \in \mathbb{R}$. The constant function $1$ is continuous everywhere. (**A** is true.)
2. **(B) Check $f \cdot g$:** On $\mathbb{Q}$, $f(x)g(x) = 1\cdot x^2 = x^2$; on $\mathbb{Q}^c$, $f(x)g(x) = (-1)\cdot 0 = 0$. By Notes Pt 18, $f\cdot g$ is continuous iff $x^2 = 0$, i.e. solely at $x = 0$. (**B** is true.)
3. **(C) Check $f + g$:** Take rational $r_n \to 0$: $f(r_n) + g(r_n) = 1 + r_n^2 \to 1$. Take irrational $s_n \to 0$: $f(s_n) + g(s_n) = -1 + 0 = -1$. Since $1 \neq -1$, $f + g$ is discontinuous at $0$. (**C** is false.)
4. **(D) Check $g'(0)$:** Note $g(0) = 0^2 = 0$. For $x \neq 0$, $\frac{g(x)-0}{x}$ equals $x$ on $\mathbb{Q}$ and $0$ on $\mathbb{Q}^c$, so in all cases $\left|\frac{g(x)-0}{x}\right| \le |x| \to 0$. Thus $g'(0) = 0$ exists. (**D** is true.)""",
        "alt": [
            r"**For (D), tangency shortcut (Notes Pt 18 + 22):** $g_1(x) = x^2$ and $g_2(x) = 0$ satisfy $g_1(0) = g_2(0) = 0$ and $g_1'(0) = g_2'(0) = 0$, confirming $g'(0) = 0$ immediately.",
        ],
        "mistake": r"""- **What goes wrong:** Assuming composing a nowhere-continuous function with itself must stay discontinuous (missing **A**), or forgetting to check $g(0)$ vs $g'(0)$ separately in **D**.
- **How to avoid it:** Always write out the exact formula of $f\circ f$, $f\cdot g$, and $f+g$ separately on $\mathbb{Q}$ and $\mathbb{Q}^c$.""",
    },
    25: {
        "fast": r"""Recall the 3 golden IVP rules (Notes Pt 20):
- **(A) True:** IVP + monotone $\implies$ continuous (no jump can occur).
- **(B) True:** IVP + values in gappy set $\mathbb{Q}$ $\implies$ constant.
- **(C) True:** IVP + injective $\implies$ strictly monotone $\implies$ continuous.
- **(D) False:** $f(x) = \frac{1}{x}\sin(1/x)$ ($f(0)=0$) satisfies IVP on $[0, 1]$ yet is unbounded!
- Answer: **A, B, C**.""",
        "standard": r"""1. **(A):** A monotone function can only have jump discontinuities (finite LHL $\neq$ RHL). If a jump existed at $c$, $f$ would skip all values strictly between $f(c^-)$ and $f(c^+)$ (except possibly $f(c)$), contradicting IVP. Hence $f$ is continuous. (**A** is true.)
2. **(B):** Suppose $f(a) \neq f(b)$. Between any two distinct real numbers lies an irrational number $\xi$. By IVP, $\exists c$ between $a, b$ with $f(c) = \xi \notin \mathbb{Q}$, contradiction! Thus $f$ is constant. (**B** is true.)
3. **(C):** If $f$ were not monotone, there would exist $x_1 < x_2 < x_3$ where $f(x_2)$ lies strictly above both $f(x_1), f(x_3)$ (or below both). Choosing $y$ between $f(x_2)$ and $\max(f(x_1), f(x_3))$ gives two points (one in $(x_1, x_2)$, one in $(x_2, x_3)$) with value $y$, contradicting injectivity! So $f$ is strictly monotone, hence continuous by (A). (**C** is true.)
4. **(D):** Define $f(x) = \frac{1}{x}\sin\frac{1}{x}$ for $x \in (0, 1]$ and $f(0) = 0$. On $(0, 1]$ it is continuous; on any $[0, b]$, $\frac{1}{x}\sin\frac{1}{x}$ swings over arbitrarily large positive and negative peaks, hitting every real number in $\mathbb{R}$. So $f$ satisfies IVP on $[0, 1]$ but is unbounded. (**D** is false.)""",
        "alt": [
            r"**For (D), Conway-style mental check:** Remember $\text{IVP} \not\Rightarrow \text{continuous}$; any unbounded version of $\sin(1/x)$ (like $\frac{1}{x}\sin(1/x)$) breaks EVT immediately.",
        ],
        "mistake": r"""- **What goes wrong:** Confusing IVP with continuity in (D) and applying the Extreme Value Theorem ("continuous on $[0,1] \implies$ bounded").
- **How to avoid it:** Always keep the counterexample $\frac{1}{x}\sin(1/x)$ in your head alongside $\sin(1/x)$.""",
    },
    26: {
        "fast": r"""- **(A) True:** $f(0) = -2 < 0 < 3 = f(1)$ and $f(1) = 3 > 0 > -1 = f(2)$ $\implies$ IVT gives $\ge 2$ zeros.
- **(B) False:** Range *contains* $[-2, 3]$, but $f$ could go below $-2$ or above $3$ elsewhere.
- **(C) True:** Convex combination $\frac{1}{4}(-2) + \frac{1}{2}(3) + \frac{1}{4}(-1) = \frac{3}{4} \in (-2, 3)$ $\implies$ IVT gives $\xi \in (0, 2)$.
- **(D) True:** Extreme Value Theorem on compact $[0, 2]$.
- Answer: **A, C, D**.""",
        "standard": r"""1. **(A):** Since $f$ is continuous on $[0, 2]$ and $f(0)f(1) = -6 < 0$, IVT gives $c_1 \in (0, 1)$ with $f(c_1) = 0$. Similarly $f(1)f(2) = -3 < 0$ gives $c_2 \in (1, 2)$ with $f(c_2) = 0$. Clearly $c_1 \neq c_2$, so $f$ attains $0$ at least twice. (**A** is true.)
2. **(B):** IVT only guarantees $[-2, 3] \subseteq f([0, 2])$. For example, $f$ could take value $10$ at $x = 0.5$ while still satisfying all three conditions. (**B** is false.)
3. **(C):** Compute $k = \frac{1}{4}(-2) + \frac{1}{2}(3) + \frac{1}{4}(-1) = -0.5 + 1.5 - 0.25 = 0.75$. Since $-2 < 0.75 < 3$ (i.e. $f(0) < k < f(1)$), IVT on $[0, 1] \subset [0, 2]$ guarantees $\xi \in (0, 1) \subset (0, 2)$ with $f(\xi) = 0.75$. (**C** is true.)
4. **(D):** Because $f$ is continuous on the closed bounded interval $[0, 2]$, the Extreme Value Theorem guarantees both a global maximum and a global minimum are attained. (**D** is true.)""",
        "alt": [
            r"**For (C), no-arithmetic check:** Positive weights summing to $1$ produce a weighted average strictly between $\min\{-2, 3, -1\}$ and $\max\{-2, 3, -1\}$; IVT hits every value in between!",
        ],
        "mistake": r"""- **What goes wrong:** Selecting (B) by thinking the three sample points pin down the exact range of $f$.
- **How to avoid it:** Always distinguish **$\supseteq$ (guaranteed by IVT)** from **$=$ (needs extra monotonicity/bound info)**.""",
    },
    27: {
        "fast": r"""1. Check derivative: $f'(x) = 5x^4 + 9x^2 + 7 \ge 7 > 0$ for all $x \in \mathbb{R}$.
2. Strictly increasing $\implies$ **one-one**.
3. Odd degree polynomial: $f(x) \to \pm\infty$ as $x \to \pm\infty$; by IVT + continuity $\implies$ **onto**.
4. Answer: **A** (one-one and onto).""",
        "standard": r"""1. **Injectivity (one-one):** Differentiate:
   $$f'(x) = 5x^4 + 9x^2 + 7.$$
   Since $x^4 \ge 0$ and $x^2 \ge 0$ for all real $x$, we have $f'(x) \ge 7 > 0$ everywhere on $\mathbb{R}$. By LMVT, for any $x_1 < x_2$, $f(x_2) - f(x_1) = f'(c)(x_2 - x_1) > 0$, so $f$ is strictly increasing and therefore one-one.
2. **Surjectivity (onto):** $f$ is continuous on $\mathbb{R}$. Its leading term $x^5$ dominates as $|x| \to \infty$, so $\lim_{x\to -\infty} f(x) = -\infty$ and $\lim_{x\to +\infty} f(x) = +\infty$.
3. For any target $k \in \mathbb{R}$, pick $a$ with $f(a) < k$ and $b$ with $f(b) > k$; by IVT, $\exists c \in (a, b)$ with $f(c) = k$. Hence $f$ is onto.
4. Thus $f$ is both one-one and onto (**A**).""",
        "alt": [
            r"**Direct algebra check:** Every term $x^5, 3x^3, 7x$ is individually strictly increasing on $\mathbb{R}$, so their sum is strictly increasing without even differentiating!",
        ],
        "mistake": r"""- **What goes wrong:** Proving $f$ is one-one and forgetting to verify surjectivity (or confusing odd-degree with even-degree polynomials, which are never onto $\mathbb{R}$).
- **How to avoid it:** Always check both: (1) sign of $f'$ for injectivity, (2) $\pm\infty$ limits + IVT for surjectivity.""",
    },
    28: {
        "fast": r"""1. Note $h(-x) = f(-x) - f(x) = -h(x)$ is **odd** for every $f$ (**D** false).
2. If $f$ is **odd** ($f(-x) = -f(x)$): $k(x) = f(x)(2f(x)) = 2[f(x)]^2$, which is **even** (**B** true).
3. If $f$ is **even**: $k(x) \equiv 0$, which is **both** even and odd, so (**A**)'s claim "NOT even" is false!
4. Answer: **B**.""",
        "standard": r"""1. Check **D**: $h(-x) = f(-x) - f(x) = -(f(x) - f(-x)) = -h(x)$. So $h$ is always **odd**, not even (counterexample: $f(x) = x \implies h(x) = 2x$). (**D** is false.)
2. Check **C**: Take $f(x) = x$. Then $k(x) = x(x - (-x)) = 2x^2$, which is even, not odd. (**C** is false.)
3. Check **A**: Suppose $f$ is even, so $f(-x) = f(x)$. Then $k(x) = f(x)(f(x) - f(x)) = 0$ for all $x$. Remember the zero function satisfies $k(-x) = 0 = k(x)$ AND $k(-x) = -k(x)$, so it is **both even and odd**. Therefore claiming $k$ is "NOT even" is false. (**A** is false.)
4. Check **B**: Suppose $f$ is odd, so $f(-x) = -f(x)$. Then $k(x) = f(x)(f(x) - (-f(x))) = 2[f(x)]^2$. Now $k(-x) = 2[f(-x)]^2 = 2[-f(x)]^2 = 2[f(x)]^2 = k(x)$, so $k$ is even. (**B** is true.)""",
        "alt": [
            r"**Test with $f(x) = 1$ (even) and $f(x) = x$ (odd):** Instantly verifies $k \equiv 0$ (even & odd) for even $f$, and $k = 2x^2$ (even) for odd $f$, eliminating A, C, and D in 10 seconds.",
        ],
        "mistake": r"""- **What goes wrong:** Choosing (A) after seeing $k \equiv 0$ is odd, forgetting that the identically zero function is **simultaneously even and odd**.
- **How to avoid it:** Whenever an option says "and NOT even" or "and NOT odd", immediately test the zero function $0$.""",
    },
}
