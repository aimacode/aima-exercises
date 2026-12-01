We use the event calculus of the chapter ($\mathit{Happens}(e, t_1, t_2)$, $\mathit{Initiates}(e, f, t)$, $\mathit{Terminates}(e, f, t)$, $T(f, t)$), event categories ($e \in \mathit{Order}(b, s, x, c)$, and so on) and $\mathit{PartOf}$ between events. The participants are a buyer $b$, a seller $s$, a product $x$ with price $\mathit{Price}(x)$, a credit card $c$ with its issuer $\mathit{Issuer}(c)$ and holder $\mathit{Holder}(c) = b$, and a carrier. The fluents are $\mathit{Ordered}(b, s, x)$, $\mathit{Authorized}(c, s, m)$ (the issuer has reserved the amount $m$ on card $c$ in favor of $s$), $\mathit{InTransit}(x)$, $\mathit{Has}(a, x)$ (possession), $\mathit{Owns}(a, x)$, $\mathit{Owes}(a_1, a_2, m)$ and $\mathit{Paid}(a_1, a_2, m)$.

The sub-events and their effects:

$$
\begin{aligned}
&e \in \mathit{Order}(b, s, x, c) \land \mathit{Happens}(e, t_1, t_2) \Rightarrow \mathit{Initiates}(e, \mathit{Ordered}(b, s, x), t_2),\\
&e \in \mathit{Authorize}(\mathit{Issuer}(c), c, s, m) \land \mathit{Happens}(e, t_1, t_2) \Rightarrow \mathit{Initiates}(e, \mathit{Authorized}(c, s, m), t_2),\\
&e \in \mathit{Ship}(s, x, b) \land \mathit{Happens}(e, t_1, t_2) \Rightarrow \mathit{Terminates}(e, \mathit{Has}(s, x), t_2) \land \mathit{Initiates}(e, \mathit{InTransit}(x), t_2)\\
&\hspace{16em} \land \mathit{Terminates}(e, \mathit{Owns}(s, x), t_2) \land \mathit{Initiates}(e, \mathit{Owns}(b, x), t_2),\\
&e \in \mathit{Deliver}(x, b) \land \mathit{Happens}(e, t_1, t_2) \Rightarrow \mathit{Terminates}(e, \mathit{InTransit}(x), t_2) \land \mathit{Initiates}(e, \mathit{Has}(b, x), t_2),\\
&e \in \mathit{Settle}(\mathit{Issuer}(c), s, m) \land \mathit{Happens}(e, t_1, t_2) \Rightarrow \mathit{Terminates}(e, \mathit{Authorized}(c, s, m), t_2) \land \mathit{Initiates}(e, \mathit{Paid}(\mathit{Issuer}(c), s, m), t_2)\\
&\hspace{16em} \land \mathit{Initiates}(e, \mathit{Owes}(\mathit{Holder}(c), \mathit{Issuer}(c), m), t_2),\\
&e \in \mathit{Bill}(\mathit{Issuer}(c), b, m) \land \mathit{Happens}(e, t_1, t_2) \Rightarrow T(\mathit{Owes}(b, \mathit{Issuer}(c), m), t_1),
\end{aligned}
$$

where the last axiom says that the statement only reports a debt that already exists; ownership is transferred at shipping (the usual "shipment contract"; with a "destination contract" the two $\mathit{Owns}$ effects move to $\mathit{Deliver}$).

The purchase is the composite event made of these sub-events, in this order:

$$
\begin{aligned}
e \in \mathit{OnlinePurchase}(b, s, x, c) \Leftrightarrow\ & \exists\,e_1, \ldots, e_6\ \ e_1 \in \mathit{Order}(b, s, x, c) \land e_2 \in \mathit{Authorize}(\mathit{Issuer}(c), c, s, \mathit{Price}(x))\\
&\land e_3 \in \mathit{Ship}(s, x, b) \land e_4 \in \mathit{Deliver}(x, b) \land e_5 \in \mathit{Settle}(\mathit{Issuer}(c), s, \mathit{Price}(x))\\
&\land e_6 \in \mathit{Bill}(\mathit{Issuer}(c), b, \mathit{Price}(x)) \land \textstyle\bigwedge_i \mathit{PartOf}(e_i, e)\\
&\land \mathit{Before}(e_1, e_2) \land \mathit{Before}(e_2, e_3) \land \mathit{Before}(e_3, e_4) \land \mathit{Before}(e_3, e_5) \land \mathit{Before}(e_5, e_6),
\end{aligned}
$$

where $\mathit{Before}$ is the interval relation of the chapter applied to the times of the events; delivery and settlement are not ordered with respect to each other, and billing may come before or after delivery. Preconditions of the steps are stated in the same style, e.g., the issuer authorizes only if the credit available on the card is at least the price at the time of the order, and the seller ships only after the authorization: $e_3 \in \mathit{Ship}(s, x, b) \land \mathit{Happens}(e_3, t_1, t_2) \Rightarrow \exists\,c\ T(\mathit{Authorized}(c, s, \mathit{Price}(x)), t_1)$. At the end of a purchase the buyer owns and has the product and owes its price to the issuer, while the seller has been paid. The general axioms for $T$ of the chapter make all these fluents persist until another event (the payment of the card bill, a return) changes them.
