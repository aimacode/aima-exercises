1.  True. $\arg\max_{c} \Pr(C = c| X_{1:n} = x_{1:n})= \arg\max_{c} \log \Pr(C = c, X_{1:n} = x_{1:n})$, and $\log \Pr(C = c, X_{1:n} = x_{1:n})$ is linear in $x_{1:n}$.

2.  False. If additional dependent features are added, accuracy may be worse. Independent features should help.

3.  False. Add-$k$ smoothing typically hurts accuracy on the training set, if anything.
