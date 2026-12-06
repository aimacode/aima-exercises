The receiver gets $n+1$ bits (message plus parity bit), each flipped independently with probability $\epsilon$. The message is received correctly when at most one of them is flipped, which has probability

$$P(\text{correct}) = (1-\epsilon)^{n+1} + (n+1)\,\epsilon\,(1-\epsilon)^n .$$

This decreases with $n$, so the maximum feasible $n$ is the largest $n$ with

$$(1-\epsilon)^{n+1} + (n+1)\,\epsilon\,(1-\epsilon)^n \geq 1-\delta .$$

There is no closed form for $n$; one finds it by trying increasing values (or by bisection).

For $\epsilon = 0.001$ and $\delta = 0.01$: $n = 147$ gives $P(\text{correct}) \approx 0.990125 \geq 0.99$, while $n = 148$ gives $P(\text{correct}) \approx 0.989998 < 0.99$. So the maximum is $n = 147$, i.e., 148 bits sent in total. As a rough check, for small $\epsilon$ the failure probability is about $\binom{n+1}{2}\epsilon^2 = \binom{148}{2} \cdot 10^{-6} \approx 0.0108$, of the right size (the approximation slightly overestimates it).
