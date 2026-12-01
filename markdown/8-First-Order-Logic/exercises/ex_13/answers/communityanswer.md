**a.** "People who speak the same language understand each other."

**b.** The second sentence says that for every $x$, $y$ and $l$ such that both speak $l$, $x$ understands $y$. Given $x$, $y$ and $l$ with $\mathit{SpeaksLanguage}(x,l) \land \mathit{SpeaksLanguage}(y,l)$, one instantiation of the second sentence (with $x$ and $y$ as they are) gives $\mathit{Understands}(x,y)$, and another (with $x$ and $y$ exchanged, since the premise is symmetric) gives $\mathit{Understands}(y,x)$; hence their conjunction holds, which is the conclusion of the first sentence for every $x$, $y$, $l$. Thus every model of the second sentence is a model of the first.

**c.** We use $\mathit{Understands}(x,y)$: $x$ understands $y$; $\mathit{Friend}(x,y)$: $x$ is a friend of $y$.

1. $\forall\,x, y\ \ \mathit{Understands}(x,y) \land \mathit{Understands}(y,x) \Rightarrow \mathit{Friend}(x,y)$.

   We read "understanding" as mutual understanding; with the one-sided reading the sentence would be $\forall\,x, y\ \mathit{Understands}(x,y) \Rightarrow \mathit{Friend}(x,y)$.

2. $\forall\,x, y, z\ \ \mathit{Friend}(x,y) \land \mathit{Friend}(y,z) \Rightarrow \mathit{Friend}(x,z)$.
