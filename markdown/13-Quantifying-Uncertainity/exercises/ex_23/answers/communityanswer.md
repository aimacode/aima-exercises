In the meningitis example $P(s \mid m) = 0.7$ and $P(m) = 1/50000$; we take $P(s \mid \lnot m) = 0.01$ (one person in a hundred without meningitis has a stiff neck). Ignoring $P(s)$, Bayes' rule gives the unnormalized values

$$P(m \mid s) \propto P(s \mid m) P(m) = 0.7 \cdot 0.00002 = 0.000014,$$

$$P(\lnot m \mid s) \propto P(s \mid \lnot m) P(\lnot m) = 0.01 \cdot 0.99998 = 0.0099998.$$

Their sum, $0.0100138$, is $P(s)$; dividing by it gives

$$\textbf{P}(M \mid s) = \langle 0.000014, 0.0099998 \rangle / 0.0100138 \approx \langle 0.0014, 0.9986 \rangle,$$

which is the value $1/700 \approx 0.0014$ of the book, up to the choice of $P(s \mid \lnot m)$; normalizing does not change the ratio of the two values, which is all that the unnormalized computation determines.
