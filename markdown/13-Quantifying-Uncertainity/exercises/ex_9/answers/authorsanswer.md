The main point of this exercise is to understand the various notations of bold versus non-bold P, and uppercase versus lowercase variable names. The rest is easy, involving a small matter of addition.

**a.** This asks for the probability that *Toothache* is true.

$$P(\mathit{toothache}) = 0.108+0.012+0.016+0.064 = 0.2$$

**d.** This asks for the vector of probability values for *Cavity*, given that either *Toothache* or *Catch* is true. First compute $P(\mathit{toothache} \lor \mathit{catch}) = 0.108+0.012+0.016+0.064+0.072+0.144 = 0.416$. Then

$$\begin{array}{lll} \mathbf{P}(\mathit{Cavity}|\mathit{toothache} \lor \mathit{catch}) = \\ \qquad \langle (0.108+0.012+0.072)/0.416, (0.016+0.064+0.144)/0.416 \rangle = \\ \qquad \langle 0.4615, 0.5385 \rangle \end{array}$$
