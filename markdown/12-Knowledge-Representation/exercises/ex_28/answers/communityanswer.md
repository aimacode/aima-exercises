The knowledge base is built around *interfaces*: a device has, for each kind of accessory it accepts, an interface (a battery type, a memory card format, a size class for cases, a lens mount), and an accessory provides an interface for its kind. Compatibility is then a single general rule, and a new line of products needs only new facts. Vocabulary:

- $\mathit{Device}(x)$, $\mathit{Accessory}(y)$; $\mathit{InOrder}(o, x)$: item $x$ is in order $o$;
- $\mathit{Accepts}(x, k, i)$: device $x$ accepts accessories of kind $k$ with interface $i$ (e.g., $k = \mathit{Battery}$, $i = \mathit{BT40}$);
- $\mathit{Provides}(y, k, i)$: accessory $y$ is of kind $k$ with interface $i$;
- $\mathit{Needs}(x, k)$: device $x$ cannot be used without an accessory of kind $k$ (e.g., a camera sold without a memory card);
- $\mathit{Different}(i, j)$: interfaces $i$ and $j$ are distinct (stated for the pairs of interfaces of the same kind, so that all rules are definite clauses).

General rules:

$$
\begin{aligned}
&\mathit{Accepts}(x, k, i) \land \mathit{Provides}(y, k, i) \Rightarrow \mathit{Compatible}(y, x),\\
&\mathit{InOrder}(o, x) \land \mathit{InOrder}(o, y) \land \mathit{Accepts}(x, k, j) \land \mathit{Provides}(y, k, i) \land \mathit{Different}(i, j) \Rightarrow \mathit{Conflict}(o, y, x),\\
&\mathit{Conflict}(o, y, x) \land \mathit{Provides}(y, k, i) \land \mathit{Accepts}(x, k, j) \land \mathit{Provides}(y', k, j) \Rightarrow \mathit{Replacement}(o, y, y'),\\
&\mathit{InOrder}(o, x) \land \mathit{Needs}(x, k) \land \mathit{Accepts}(x, k, j) \land \mathit{Provides}(y', k, j) \land \lnot\mathit{Covered}(o, x, k) \Rightarrow \mathit{Suggest}(o, y'),\\
&\mathit{InOrder}(o, y) \land \mathit{Provides}(y, k, j) \land \mathit{Accepts}(x, k, j) \Rightarrow \mathit{Covered}(o, x, k).
\end{aligned}
$$

An order $o$ is compatible if there is no $\mathit{Conflict}(o, y, x)$; for each conflict the knowledge base proposes the replacements $y'$ of the same kind with the interface that the device accepts, and for each accessory that a device needs and the order does not cover it suggests an additional item (the rule for $\mathit{Suggest}$ uses negation as failure, i.e., the closed-world assumption on the order). A device with several acceptable interfaces for the same kind (e.g., two card formats) simply has several $\mathit{Accepts}$ facts, and then the rule for $\mathit{Conflict}$ must require that the accessory match none of them, which is again a negation as failure. Numeric constraints, such as the maximum card capacity supported by a camera, are added as a further condition on the first rule, $\mathit{Capacity}(y) \le \mathit{MaxCapacity}(x, k)$.

Facts for a line of digital cameras (the model names are invented):

$$
\begin{aligned}
&\mathit{Device}(\mathit{CamA}),\ \mathit{Accepts}(\mathit{CamA}, \mathit{Battery}, \mathit{BT40}),\ \mathit{Accepts}(\mathit{CamA}, \mathit{Card}, \mathit{SD}),\ \mathit{Accepts}(\mathit{CamA}, \mathit{Case}, \mathit{Compact}),\ \mathit{Needs}(\mathit{CamA}, \mathit{Card}),\\
&\mathit{Device}(\mathit{CamB}),\ \mathit{Accepts}(\mathit{CamB}, \mathit{Battery}, \mathit{BT60}),\ \mathit{Accepts}(\mathit{CamB}, \mathit{Card}, \mathit{CFexpress}),\ \mathit{Accepts}(\mathit{CamB}, \mathit{Case}, \mathit{Large}),\ \mathit{Needs}(\mathit{CamB}, \mathit{Card}),\\
&\mathit{Provides}(\mathit{Bat1}, \mathit{Battery}, \mathit{BT40}),\ \mathit{Provides}(\mathit{Bat2}, \mathit{Battery}, \mathit{BT60}),\ \mathit{Provides}(\mathit{Card1}, \mathit{Card}, \mathit{SD}),\ \mathit{Provides}(\mathit{Card2}, \mathit{Card}, \mathit{CFexpress}),\\
&\mathit{Provides}(\mathit{Case1}, \mathit{Case}, \mathit{Compact}),\ \mathit{Provides}(\mathit{Case2}, \mathit{Case}, \mathit{Large}),\\
&\mathit{Different}(\mathit{BT40}, \mathit{BT60}),\ \mathit{Different}(\mathit{BT60}, \mathit{BT40}),\ \mathit{Different}(\mathit{SD}, \mathit{CFexpress}),\ \ldots
\end{aligned}
$$

For the order $O_1$ with $\mathit{CamA}$ and $\mathit{Bat2}$, the knowledge base derives $\mathit{Conflict}(O_1, \mathit{Bat2}, \mathit{CamA})$, $\mathit{Replacement}(O_1, \mathit{Bat2}, \mathit{Bat1})$ and, since no card is in the order, $\mathit{Suggest}(O_1, \mathit{Card1})$. Extending the knowledge base to another line of products requires only the kinds of accessories and the interfaces of that line, e.g., for phones $\mathit{Accepts}(\mathit{PhoneX}, \mathit{Charger}, \mathit{USBC})$ and $\mathit{Accepts}(\mathit{PhoneX}, \mathit{Cover}, \mathit{PhoneXShape})$, and for laptops $\mathit{Accepts}(\mathit{LaptopY}, \mathit{Memory}, \mathit{DDR5SODIMM})$; the rules do not change.
