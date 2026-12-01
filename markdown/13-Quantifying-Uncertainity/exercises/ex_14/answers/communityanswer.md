The message, with its parity bit, has $n+1$ bits, each flipped independently with probability $\epsilon$. It is received correctly if no bit is flipped or exactly one bit is flipped (the latter being corrected), so

$$
P(\text{correct}) = (1-\epsilon)^{n+1} + (n+1)\,\epsilon\,(1-\epsilon)^{n},
$$

which decreases as $n$ grows. The maximum feasible $n$ is therefore the largest $n$ such that $(1-\epsilon)^{n+1} + (n+1)\,\epsilon\,(1-\epsilon)^{n} \ge 1 - \delta$; there is no closed form, but the inequality is easily solved numerically by increasing $n$ until it fails. For $\epsilon = 0.002$ and $\delta = 0.01$ one finds that $n = 73$ gives $P(\text{correct}) \approx 0.99018$ and $n = 74$ gives $P(\text{correct}) \approx 0.98992 < 0.99$; hence the maximum is $n = 73$. (The approximation $P(\text{at least 2 errors}) \approx \binom{n+1}{2}\epsilon^{2} \le \delta$ gives $n + 1 \approx \sqrt{2\delta}/\epsilon \approx 71$, of the same order.)
