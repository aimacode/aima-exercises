**1. True.** Suppose $\alpha \models \gamma$ (the case $\beta \models \gamma$ is symmetric). Every model of $\alpha \land \beta$ is a model of $\alpha$, hence a model of $\gamma$, so $(\alpha \land \beta) \models \gamma$.

**2. True.** Every model of $\alpha$ is a model of $\beta \land \gamma$, and every model of $\beta \land \gamma$ is a model of $\beta$ and of $\gamma$. Hence $\alpha \models \beta$ and $\alpha \models \gamma$.

**3. False.** Take $\alpha = B \lor C$, $\beta = B$, $\gamma = C$. Then $\alpha \models \beta \lor \gamma$ trivially, but the model $B = false$, $C = true$ shows $\alpha \not\models \beta$, and the model $B = true$, $C = false$ shows $\alpha \not\models \gamma$.
