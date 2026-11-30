**1. True.** Suppose $\alpha \models \gamma$ (the case $\beta \models \gamma$ is symmetric). Every model of $\alpha \land \beta$ is a model of $\alpha$, hence a model of $\gamma$, so $(\alpha \land \beta) \models \gamma$.

**2. False.** Take $\alpha = A$, $\beta = B$, $\gamma = A \land B$. Then $(\alpha \land \beta) \models \gamma$, but $A \not\models A \land B$ (the model $A = true$, $B = false$) and $B \not\models A \land B$.

**3. False.** Take $\alpha = B \lor C$, $\beta = B$, $\gamma = C$. Then $\alpha \models \beta \lor \gamma$ trivially, but the model $B = false$, $C = true$ shows $\alpha \not\models \beta$, and the model $B = true$, $C = false$ shows $\alpha \not\models \gamma$.
