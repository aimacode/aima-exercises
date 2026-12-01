**Numbers.** An $n$-bit binary number is represented as a list of bits, least significant first, built with $Nil$ and $Cons$ (e.g., 11, i.e., $1011$ in binary, is $Cons(1, Cons(1, Cons(0, Cons(1, Nil))))$). We extend the vocabulary of the chapter with the predicate $Add(x, y, c, z)$, meaning that the list $z$ is the binary sum of the numbers $x$ and $y$ (of the same length) plus the carry bit $c$; it is defined by recursion on the length, with a one-bit addition at each step:

$$\forall c\;\; Add(Nil, Nil, c, Cons(c, Nil)),$$

$$\forall a, b, c, x, y, s, c', z\;\; FullAdd(a, b, c, s, c') \land Add(x, y, c', z) \Rightarrow Add(Cons(a, x), Cons(b, y), c, Cons(s, z)),$$

where $FullAdd(a, b, c, s, c')$ holds when $a + b + c = s + 2c'$, i.e., for the 8 ground facts $FullAdd(0,0,0,0,0)$, $FullAdd(0,0,1,1,0)$, $\ldots$, $FullAdd(1,1,1,1,1)$. The sum of two $n$-bit numbers has $n+1$ bits, the last one being the final carry.

**The circuit.** With the vocabulary of the chapter (terminals $In(i, g)$ and $Out(i, g)$, $Signal$, $Connected$, and the one-bit adder $Ad$ of Figure 8.6, whose inputs 1 and 2 are the bits to add, input 3 is the carry and outputs 1 and 2 are the sum and the carry), the four-bit adder $C_4$ has the inputs $In(1, C_4), \ldots, In(4, C_4)$ for the bits $x_0, \ldots, x_3$ of the first number, $In(5, C_4), \ldots, In(8, C_4)$ for $y_0, \ldots, y_3$, and the outputs $Out(1, C_4), \ldots, Out(5, C_4)$ for $z_0, \ldots, z_4$. Its components are four one-bit adders $Ad_1, \ldots, Ad_4$, described by the axioms of Figure 8.6, with

$$Connected(In(i, C_4), In(1, Ad_i)),\quad Connected(In(4 + i, C_4), In(2, Ad_i)),\quad Connected(Out(1, Ad_i), Out(i, C_4))$$

for $i = 1, \ldots, 4$, the carries chained by $Connected(Out(2, Ad_i), In(3, Ad_{i+1}))$ for $i = 1, 2, 3$, the last carry connected to the fifth output, $Connected(Out(2, Ad_4), Out(5, C_4))$, and the first carry-in fixed by $Signal(In(3, Ad_1)) = 0$.

**Verification.** The adder is correct if, for all the input signals, the output signals are the sum, i.e., if the knowledge base entails

$$\forall x_0, \ldots, x_3, y_0, \ldots, y_3\;\; \Big(\bigwedge_{i} Signal(In(i+1, C_4)) = x_i \land Signal(In(i+5, C_4)) = y_i\Big) \Rightarrow \exists z\;\; Add(X, Y, 0, z) \land z = Z,$$

where $X$, $Y$ and $Z$ are the lists $[x_0, \ldots, x_3]$, $[y_0, \ldots, y_3]$ and $[Signal(Out(1, C_4)), \ldots, Signal(Out(5, C_4))]$. Since the bits are finitely many, this can be checked with $2^8 = 256$ ground queries, one per pair of inputs, each asking for the output signals and comparing them with the answer of the query $Add(X, Y, 0, z)$. For instance, $Add([1,1,0,1], [0,1,1,0], 0, z)$ (i.e., $11 + 6$) has the unique answer $z = [1,0,0,0,1]$, i.e., 17, and the circuit must produce the same five signals. The recursive definition of $Add$ answers all these queries by backward chaining, and with the carry-in as an extra input it also covers the chaining of several four-bit adders.
