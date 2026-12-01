Let $G$ be the network and $G'$ the network with the added link $Y\rightarrow X$, which must keep the graph acyclic; the only CPT that changes is that of $X$, whose parents $\textbf{U}$ become $\textbf{U}\cup\lbrace Y\rbrace$. With complete data the likelihood is a product over the nodes, and the two networks have the same factors except that of $X$.

Every distribution that $G$ can represent can also be represented by $G'$: given parameters $\boldsymbol{\theta}$ for $G$, set the parameters $\boldsymbol{\theta}'$ of $G'$ equal to them for every node other than $X$, and set the CPT of $X$ in $G'$ to ignore $Y$,

$$P'(X=x\mid\textbf{U}=\textbf{u}, Y=y) = P(X=x\mid\textbf{U}=\textbf{u})\qquad\text{for every value } y\ .$$

The two networks then define the same joint distribution, and give any data set the same likelihood: $L_{G'}(\boldsymbol{\theta}') = L_G(\boldsymbol{\theta})$. Let $\boldsymbol{\theta}^\ast$ be the maximum-likelihood parameters for $G$, and $\boldsymbol{\theta}^{\ast\prime}$ the parameters for $G'$ built from them in this way; since the maximum of $L_{G'}$ is taken over all the parameters of $G'$, among which $\boldsymbol{\theta}^{\ast\prime}$,

$$\max_{\boldsymbol{\theta}'}L_{G'}(\boldsymbol{\theta}') \ge L_{G'}(\boldsymbol{\theta}^{\ast\prime}) = L_G(\boldsymbol{\theta}^\ast) = \max_{\boldsymbol{\theta}}L_G(\boldsymbol{\theta})\ ,$$

i.e., the likelihood after recomputing the maximum-likelihood parameters cannot be lower than before. Equality holds when the maximum-likelihood CPT of $X$ in $G'$ ignores $Y$, i.e., when, in the data, the empirical distribution of $X$ given $\textbf{U}$ is the same for every value of $Y$. Otherwise the likelihood strictly increases, which is why maximum likelihood, without a penalty, always prefers the fully connected network, and why structure learning needs a penalty on complexity (cf. section 20.2).
