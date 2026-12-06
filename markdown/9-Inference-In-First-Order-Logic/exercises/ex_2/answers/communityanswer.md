The rule is **Existential Introduction**:

$$\frac{\alpha}{\exists\,v\;\alpha'}$$

where $\alpha'$ is obtained from $\alpha$ by replacing one or more occurrences of a ground term $g$ by the variable $v$. The conditions are:

- $g$ is a ground term (it contains no variables), so that no quantifier in $\alpha$ binds anything inside it;
- $v$ does not occur in $\alpha$, so that the new quantifier does not capture other occurrences of $v$, and the occurrences of $v$ introduced in $\alpha'$ are not inside the scope of a quantifier on $v$ in $\alpha$.

In the example, taking $g = Jerry$ and $v = x$ gives $\exists\,x\;Likes(x,IceCream)$. The rule is sound: if $\alpha$ holds in a model, the object denoted by $g$ is a witness for $v$. Replacing only some occurrences is allowed, e.g., from $Likes(Jerry,Jerry)$ one may infer both $\exists\,x\;Likes(x,Jerry)$ and $\exists\,x\;Likes(x,x)$.
