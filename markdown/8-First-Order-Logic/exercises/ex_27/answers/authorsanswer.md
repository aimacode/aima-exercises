**a.** "No two people have the same social security number."

$$\lnot \exists\,x,y,n\; \mathit{Person}(x) \land \mathit{Person}(y) \Rightarrow [\mathit{HasSS}\#(x,n) \land \mathit{HasSS}\#(y,n)].$$

This uses $\Rightarrow$ with $\exists$. It also says that no person has a social security number because it doesn't restrict itself to the cases where $x$ and $y$ are not equal. Correct version:

$$\lnot \exists\,x,y,n\; \mathit{Person}(x) \land \mathit{Person}(y) \land \lnot(x=y) \land [\mathit{HasSS}\#(x,n) \land \mathit{HasSS}\#(y,n)]$$

**b.** "John's social security number is the same as Mary's."

$$\exists\,n\; \mathit{HasSS}\#(\mathit{John},n) \land \mathit{HasSS}\#(\mathit{Mary},n).$$

This is OK.

**c.** "Everyone's social security number has nine digits."

$$\forall\,x,n\; \mathit{Person}(x) \Rightarrow [\mathit{HasSS}\#(x,n) \land \mathit{Digits}(n,9)].$$

This says that everyone has every number. $\mathit{HasSS}\#(x,n)$ should be in the premise:

$$\forall\,x,n\; \mathit{Person}(x) \land \mathit{HasSS}\#(x,n) \Rightarrow \mathit{Digits}(n,9)$$

**d.** Here $\mathit{SS}\#(x)$ denotes the social security number of $x$. Using a function enforces the rule that everyone has just one.

$$\begin{array}{l} \lnot \exists\,x,y\; \mathit{Person}(x) \land \mathit{Person}(y) \Rightarrow [\mathit{SS}\#(x) = \mathit{SS}\#(y)]\\ \mathit{SS}\#(\mathit{John}) = \mathit{SS}\#(\mathit{Mary})\\ \forall\,x\; \mathit{Person}(x) \Rightarrow \mathit{Digits}(\mathit{SS}\#(x),9) \end{array}$$
