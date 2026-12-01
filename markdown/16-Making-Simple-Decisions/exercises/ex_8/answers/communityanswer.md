With the amounts in dollars, the lotteries are $A=[0.8, 4000; 0.2, 0]$, $B=[1.0, 3000]$, $C=[0.2, 4000; 0.8, 0]$ and $D=[0.25, 3000; 0.75, 0]$. Note that $C$ and $D$ are the lotteries $A$ and $B$ played with probability 0.25 and replaced by $0$ otherwise; in fact, by the axiom of decomposability,

$$[0.25, A; 0.75, 0] \sim [0.25\cdot 0.8, 4000; 0.25\cdot 0.2 + 0.75, 0] = [0.2, 4000; 0.8, 0] = C\ ,$$

$$[0.25, B; 0.75, 0] \sim [0.25, 3000; 0.75, 0] = D\ .$$

The axiom of substitutability, in the form with $\succ$ in place of $\sim$ that the book states right after it, gives, from $B \succ A$, $[0.25, B; 0.75, 0] \succ [0.25, A; 0.75, 0]$; by the two equivalences above (and transitivity, cf. section 16.2) this gives $D \succ C$. Orderability allows exactly one of $C\succ D$, $D\succ C$ and $C\sim D$, and therefore $B\succ A$ and $C\succ D$ cannot hold together for an agent that satisfies substitutability (and decomposability, which is used to identify $C$ and $D$ with the compound lotteries). In terms of utilities the same contradiction appears: with $U(0)=0$, $B\succ A$ means $U(3000) > 0.8U(4000)$, while $C\succ D$ means $0.2U(4000) > 0.25U(3000)$, i.e., $U(3000) < 0.8U(4000)$.
