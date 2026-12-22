The simplest way to solve this is to realize that

$$\mathbf{P}(B = \mathit{true}) =\ \mathbf{P}(B = \mathit{true} \,|\, A = \mathit{true})\mathbf{P}(A = \mathit{true}) + \mathbf{P}(B = \mathit{true} \,|\, A = \mathit{false})\mathbf{P}(A = \mathit{false}).$$

Using this fact, you can solve for $\mathbf{P}(B = \mathit{true} \,|\, A = \mathit{false})$:

$$\begin{aligned} \left(1\right)\left(\frac{1}{2}\right) + \mathbf{P}(B = \mathit{true} \,|\, A = \mathit{false}) \left(\frac{1}{2}\right) &= \frac{3}{4}\\ \implies \mathbf{P}(B = \mathit{true} \,|\, A = \mathit{false}) &= \frac{1}{2}\\ \end{aligned}$$
