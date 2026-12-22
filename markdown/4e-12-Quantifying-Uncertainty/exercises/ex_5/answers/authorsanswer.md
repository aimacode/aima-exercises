Since $X$ and $Y$ are independent, we have that $P(X=x,Y=y) = P(X=x) P(Y=y)$ for all $x$ and $y$, so it suffices to determine the marginal distributions $P(X)$ and $P(Y)$.

We begin with $P(X)$. First observe that

$$\frac{P(X=1,Y=1)}{P(X=2,Y=1)} = \frac{P(X=1)P(Y=1)}{P(X=2)P(Y=1)} = \frac{P(X=1)}{P(X=2)} = \frac{1/4}{1/6} = \frac{3}{2}.$$

Combining this with the fact that any probability distribution sums to 1, we find that

$$P(X=1) + P(X=2) + P(X=3) = \frac{3}{2} \cdot P(X=2) + P(X=2) + \frac{1}{6} = \frac{5}{2} \cdot P(X=2) + \frac{1}{6} = 1,$$

which implies $P(X=2) = 1/3$. It follows that $P(X=1) = (3/2) \cdot P(X=2) = 1/2$.

To recover the marginal distribution of $Y$, we note that

$$\begin{aligned} P(X=1,Y=1) &= P(X=1)P(Y=1) = (1/2) \cdot P(Y=1) = 1/4, \\ P(X=1,Y=2) &= P(X=1)P(Y=2) = (1/2) \cdot P(Y=2) = 1/16, \end{aligned}$$

so $P(Y=1) = 1/2$ and $P(Y=2) = 1/8$. It follows that $P(Y=3) = 1 - P(Y=1) - P(Y=2) = 3/8$. Hence the missing entries are $P(X=1,Y=3)=3/16$, $P(X=2,Y=3)=1/8$, $P(X=3,Y=1)=1/12$, $P(X=3,Y=2)=1/48$, and $P(X=3,Y=3)=1/16$.
