First observe that the cumulative distribution function for $\max\{X_1,\ldots,X_k\}$ is $(F(x))^k$ since

$$\begin{aligned} 	P(\max\{X_1,\ldots,X_k\} \le x) 	&= P(X_1 \le x, \ldots, X_k \le x) \\ 	&= P(X_1 \le x) \ldots P(X_k \le x) \\	 	&= F(x)^k \end{aligned}$$

where the second to last step follows by independence. The result follows as the probability density function is the derivative of the cumulative distribution function.
