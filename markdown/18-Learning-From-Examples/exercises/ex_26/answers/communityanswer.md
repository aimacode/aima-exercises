No closed formula is known for the number $T(n)$ of Boolean functions of $n$ inputs that a threshold perceptron can represent (the linearly separable, or threshold, functions); the exact values are known only for small $n$, and the asymptotic order is known.

For small $n$ the count can be done by checking, for each of the $2^{2^n}$ functions, whether the linear program "find $\textbf{w}$ and $w_0$ with $\textbf{w}\cdot\textbf{x} + w_0 \ge 1$ on the positive inputs and $\le -1$ on the negative ones" is feasible. This gives $T(1) = 4$ (all the functions of one input), $T(2) = 14$ (all but XOR and its negation), and $T(3) = 104$ of the 256 functions of three inputs. The known values continue as $T(4) = 1882$ of 65,536, $T(5) = 94{,}572$ of about $4.3\cdot 10^9$, and $T(6) = 15{,}028{,}134$ of about $1.8\cdot 10^{19}$; the fraction of representable functions falls very fast.

The order of growth is known instead. A threshold function is determined by how the hyperplane splits the $2^n$ points of the hypercube, and a classical counting argument (Cover, 1965) bounds the number of dichotomies of $N$ points in $n$ dimensions by a hyperplane with an offset by $2\sum_{i=0}^{n}\binom{N-1}{i}$, which for $N=2^n$ gives $T(n) \le 2^{n^2}$ (roughly). Zuev (1989) proved that this bound is tight to first order in the exponent, i.e., that $\log_2 T(n)$ is asymptotic to $n^2$, and therefore

$$\log_2 T(n) = \Theta(n^2)\ ,\qquad\text{i.e.,}\qquad T(n) = 2^{\Theta(n^2)}\ ,$$

an infinitesimal fraction of the $2^{2^n}$ Boolean functions, since $n^2$ is negligible with respect to $2^n$. This is the counting counterpart of the remark in the chapter that a single perceptron cannot represent functions such as XOR, i.e., the parity of two inputs.
