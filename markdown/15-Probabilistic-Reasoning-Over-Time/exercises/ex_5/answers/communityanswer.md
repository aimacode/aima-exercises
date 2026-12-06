Let $\boldsymbol{\ell}_{1:t}$ be the vector of unnormalized forward messages, $\boldsymbol{\ell}_{1:t}(i) = P(X_t = i, \mathbf{e}_{1:t})$; the recursion is the matrix filtering equation without the normalizing constant $\alpha$,

$$\boldsymbol{\ell}_{1:t+1} = \mathbf{O}_{t+1}\mathbf{T}^\top \boldsymbol{\ell}_{1:t}\ ,\qquad \boldsymbol{\ell}_{1:0} = \mathbf{P}(X_0)\ ,$$

and the likelihood is the sum of its entries, $L_{1:t} = P(\mathbf{e}_{1:t}) = \mathbf{1}^\top \boldsymbol{\ell}_{1:t}$. Each step costs $O(S^2)$ operations, as in filtering (cf. the matrix filtering equation). Since the entries of $\boldsymbol{\ell}_{1:t}$ underflow for long sequences, in practice one runs the normalized filter and accumulates the logarithms of the normalizers: if $c_{t+1} = \mathbf{1}^\top \mathbf{O}_{t+1}\mathbf{T}^\top \mathbf{f}_{1:t}$, then $\log L_{1:t} = \sum_{k=1}^{t}\log c_k$.

For the umbrella world with prior $\langle 0.5, 0.5\rangle$ one has $\boldsymbol{\ell}_{1:1} = \langle 0.45, 0.1\rangle$, hence $P(u_1) = 0.55$, and one more step gives $\boldsymbol{\ell}_{1:2} = \langle 0.9\cdot 0.345,\ 0.2\cdot 0.205\rangle = \langle 0.3105, 0.041\rangle$, hence $P(u_1, u_2) = 0.3515$.
