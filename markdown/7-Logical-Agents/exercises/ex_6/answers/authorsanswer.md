Remember, $\alpha \models \beta$ iff in every model in which $\alpha$ is true, $\beta$ is also true. Therefore,

**a.** $\alpha$ is valid if and only if $\mathit{True}\models \alpha$.

Forward: If $\alpha$ is *valid* it is true in all models, hence it is true in all models of $\mathit{True}$. Backward: if $\mathit{True}\models \alpha$ then $\alpha$ must be true in all models of $\mathit{True}$, i.e., in all models, hence $\alpha$ must be valid.

**b.** For any $\alpha$, $\mathit{False}\models \alpha$.

$False$ doesn't hold in any model, so $\alpha$ trivially holds in every model of $False$.

**c.** $\alpha\models \beta$ if and only if the sentence $(\alpha \Rightarrow \beta)$ is valid.

Both sides are equivalent to the assertion that there is no model in which $\alpha$ is true and $\beta$ is false, i.e., no model in which $\alpha\Rightarrow \beta$ is false.

**d.** $\alpha \equiv \beta$ if and only if the sentence $(\alpha\Leftrightarrow \beta)$ is valid.

Both sides are equivalent to the assertion that $\alpha$ and $\beta$ have the same truth value in every model.

**e.** $\alpha\models \beta$ if and only if the sentence $(\alpha \land \lnot \beta)$ is unsatisfiable.

As in **c**, both sides are equivalent to the assertion that there is no model in which $\alpha$ is true and $\beta$ is false.
