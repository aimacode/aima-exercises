Throughout, $M(\alpha)$ is the set of models of $\alpha$ and $\alpha \models \beta$ means $M(\alpha) \subseteq M(\beta)$.

**1.** $M(True)$ is the set of all models. $True \models \alpha$ iff every model is in $M(\alpha)$, which is the definition of $\alpha$ being valid.

**2.** $M(False)$ is empty, and the empty set is a subset of $M(\alpha)$ for every $\alpha$.

**3.** $\alpha \Rightarrow \beta$ is false exactly in the models where $\alpha$ is true and $\beta$ is false. It is valid iff there is no such model, i.e., iff every model of $\alpha$ is a model of $\beta$, i.e., iff $\alpha \models \beta$.

**4.** $\alpha \equiv \beta$ means $\alpha \models \beta$ and $\beta \models \alpha$. By part 3 this holds iff $\alpha \Rightarrow \beta$ and $\beta \Rightarrow \alpha$ are both valid, i.e., iff their conjunction is valid (a conjunction is true in a model iff both conjuncts are), and that conjunction is equivalent to $\alpha \Leftrightarrow \beta$.

**5.** A sentence is valid iff its negation is unsatisfiable. By part 3, $\alpha \models \beta$ iff $\alpha \Rightarrow \beta$ is valid, iff $\lnot(\alpha \Rightarrow \beta)$ is unsatisfiable, and $\lnot(\alpha \Rightarrow \beta) \equiv \lnot(\lnot\alpha \lor \beta) \equiv \alpha \land \lnot \beta$.
