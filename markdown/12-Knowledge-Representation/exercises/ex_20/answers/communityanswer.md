We use event categories as in the chapter: $e \in \mathit{Give}(a, b, x)$ means that $e$ is an event in which agent $a$ gives object $x$ to agent $b$, with the effect

$$
e \in \mathit{Give}(a, b, x) \land \mathit{Happens}(e, t_1, t_2) \Rightarrow \mathit{Terminates}(e, \mathit{Owns}(a, x), t_2) \land \mathit{Initiates}(e, \mathit{Owns}(b, x), t_2),
$$

and $\mathit{Owns}(a, x)$ must hold at $t_1$. A trade is an event made of two gives in opposite directions, each the condition of the other:

$$
e \in \mathit{Trade}(a, x, b, y) \Leftrightarrow \exists\,e_1, e_2\ \ \mathit{PartOf}(e_1, e) \land \mathit{PartOf}(e_2, e) \land e_1 \in \mathit{Give}(a, b, x) \land e_2 \in \mathit{Give}(b, a, y) \land \mathit{Agreed}(a, b, x, y, e),
$$

where $\mathit{Agreed}(a, b, x, y, e)$ says that the two agents agreed, before $e$, to exchange $x$ for $y$ (without it, two gifts that happen to cross would be a trade). Buying is a trade in which one of the objects is a sum of money: $b$ buys $x$ from $s$ for the amount $m$ when $b$ gives $m$ and $s$ gives $x$,

$$
e \in \mathit{Buy}(b, x, s, m) \Leftrightarrow e \in \mathit{Trade}(b, m, s, x) \land m \in \mathit{Money},
$$

and selling is the same event seen from the other side, $e \in \mathit{Sell}(s, x, b, m) \Leftrightarrow e \in \mathit{Buy}(b, x, s, m)$; the price is then $\mathit{Price}(x, e) = \mathit{Value}(m)$, e.g., $\mathit{Dollars}(7)$. With this definition the money is a physical object (a collection of bills and coins) whose ownership passes from the buyer to the seller, which is the primitive notion of ownership that the next exercise questions.
