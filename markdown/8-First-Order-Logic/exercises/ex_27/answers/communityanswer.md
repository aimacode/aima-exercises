The predicate HasSS# is written $\mathit{HasSSN}$ below, and the function SS# is written $\mathit{SSN}$.

**1. Not a good translation**, for two reasons. First, $\exists$ is used with $\Rightarrow$: $\lnot \exists x, y, n \ (A \Rightarrow B)$ is equivalent to $\forall x, y, n \ (A \land \lnot B)$, which says that every object is a person. Second, nothing requires $x$ and $y$ to be different people, and every person has the same number as himself. Corrected:

$$\lnot \exists x, y, n \ \mathit{Person}(x) \land \mathit{Person}(y) \land x \neq y \land \mathit{HasSSN}(x, n) \land \mathit{HasSSN}(y, n) .$$

**2. Good translation**, provided each person has only one social security number (otherwise it says only that they share one of their numbers).

**3. Not a good translation.** Since $n$ is universally quantified over the whole implication, it says that every person has every object as a social security number, and that every object has nine digits. Corrected:

$$\forall x, n \ \mathit{Person}(x) \land \mathit{HasSSN}(x, n) \Rightarrow \mathit{Digits}(n, 9) ,$$

or, if it must also assert that everyone has a number, $\forall x \ \mathit{Person}(x) \Rightarrow \exists n \ \mathit{HasSSN}(x, n) \land \mathit{Digits}(n, 9)$.

**4.** With the function the variable $n$ disappears, since every object is assumed to have exactly one number $\mathit{SSN}(x)$. The uncorrected sentences become

1. $\lnot \exists x, y \ \mathit{Person}(x) \land \mathit{Person}(y) \Rightarrow \mathit{SSN}(x) = \mathit{SSN}(y)$,
2. $\mathit{SSN}(\mathit{John}) = \mathit{SSN}(\mathit{Mary})$,
3. $\forall x \ \mathit{Person}(x) \Rightarrow \mathit{Digits}(\mathit{SSN}(x), 9)$.

The function version also removes the error in the third sentence: there is no free choice of $n$ left to quantify badly. The first sentence keeps both of its errors; corrected, it is $\forall x, y \ \mathit{Person}(x) \land \mathit{Person}(y) \land x \neq y \Rightarrow \mathit{SSN}(x) \neq \mathit{SSN}(y)$.
