**Gates.** The basic gates are given by their truth tables as ground facts:

- $\mathit{AND}(0,0,0)$, $\mathit{AND}(0,1,0)$, $\mathit{AND}(1,0,0)$, $\mathit{AND}(1,1,1)$;
- $\mathit{OR}(0,0,0)$, $\mathit{OR}(0,1,1)$, $\mathit{OR}(1,0,1)$, $\mathit{OR}(1,1,1)$;
- $\mathit{XOR}(0,0,0)$, $\mathit{XOR}(0,1,1)$, $\mathit{XOR}(1,0,1)$, $\mathit{XOR}(1,1,0)$.

**One-bit adder.** In the full adder of the chapter, inputs $i_1, i_2$ and carry-in $c$ produce the sum $s$ and carry-out $c'$: $X_1$ computes $x = i_1 \oplus i_2$, $X_2$ computes $s = x \oplus c$, $A_1$ computes $a_1 = i_1 \land i_2$, $A_2$ computes $a_2 = x \land c$, and $O_1$ computes $c' = a_2 \lor a_1$. Each internal wire becomes a shared variable:

$$\forall i_1, i_2, c, s, c', x, a_1, a_2 \ \mathit{XOR}(i_1, i_2, x) \land \mathit{XOR}(x, c, s) \land \mathit{AND}(i_1, i_2, a_1) \land \mathit{AND}(x, c, a_2) \land \mathit{OR}(a_2, a_1, c') \Rightarrow \mathit{Adder}(i_1, i_2, c, s, c') .$$

**Four-bit adder.** The four one-bit adders are chained through their carries; the first has carry-in 0 and the carry-out of the last is $z_4$:

$$\forall x_0, \ldots, x_3, y_0, \ldots, y_3, z_0, \ldots, z_4, c_1, c_2, c_3 \ \mathit{Adder}(x_0, y_0, 0, z_0, c_1) \land \mathit{Adder}(x_1, y_1, c_1, z_1, c_2) \land \mathit{Adder}(x_2, y_2, c_2, z_2, c_3) \land \mathit{Adder}(x_3, y_3, c_3, z_3, z_4)$$

$$\Rightarrow \mathit{Adder4}(x_0, x_1, x_2, x_3, y_0, y_1, y_2, y_3, z_0, z_1, z_2, z_3, z_4) .$$

With $\Rightarrow$ these are definite clauses and backward chaining finds exactly the consistent tuples; to also prove that a tuple is *not* consistent, each rule must be a biconditional with the internal wires existentially quantified on the right-hand side.

**Verification queries.** Compare the circuit with the arithmetic specification. For the one-bit adder, for each of the 8 input combinations ask $\exists s, c' \ \mathit{Adder}(i_1, i_2, c, s, c')$ and check that the unique answer satisfies $i_1 + i_2 + c = s + 2c'$; equivalently, prove

$$\forall i_1, i_2, c, s, c' \ \mathit{Adder}(i_1, i_2, c, s, c') \Leftrightarrow i_1 + i_2 + c = s + 2c' .$$

For the four-bit adder, do the same for the 256 input combinations, checking $\sum_{k=0}^{4} 2^k z_k = \sum_{k=0}^{3} 2^k (x_k + y_k)$ (or verify each stage and rely on the composition).

**Queries not supported.** The representation has no objects for gates, terminals or wires: internal signals are anonymous variables. So it cannot answer questions about the structure of the circuit (which gates exist, what type a gate has, what a given terminal is connected to, how many gates there are), it cannot ask for the value on a particular internal wire as a named object, and it cannot support diagnosis, e.g., "given these observed inputs and outputs, which gate is faulty?", which requires being able to assume that a specific gate does not behave as its type says. The representation of the chapter, with $\mathit{Type}$, $\mathit{Connected}$ and $\mathit{Signal}$ on named terminals, supports all of these.
