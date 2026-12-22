There are three stages to go through. In the first stage, we define the concepts of one-bit and $n$-bit addition. Then, we specify one-bit and $n$-bit adder circuits. Finally, we verify that the $n$-bit adder circuit does $n$-bit addition.

One-bit addition is easy. Let $Add_1$ be a function of three one-bit arguments (the third is the carry bit). The result of the addition is a list of bits representing a 2-bit binary number, least significant digit first:

$$\begin{array}{lll} Add_1(0,0,0) = [0,0]\\ Add_1(0,0,1) = [1,0]\\ Add_1(0,1,0) = [1,0]\\ Add_1(0,1,1) = [0,1]\\ Add_1(1,0,0) = [1,0]\\ Add_1(1,0,1) = [0,1]\\ Add_1(1,1,0) = [0,1]\\ Add_1(1,1,1) = [1,1] \end{array}$$

$n$-bit addition builds on one-bit addition. Let $Add_n(x_1,x_2,b)$ be a function that takes two lists of binary digits of length $n$ (least significant digit first) and a carry bit (initially 0), and constructs a list of length $n+1$ that represents their sum. (It will always be exactly $n+1$ bits long, even when the leading bit is 0&mdash;the leading bit is the overflow bit.)

$$\begin{array}{lll} Add_n([],[],b) = [b] \\ Add_1(b_1,b_2,b) = [b_3,b_4] \Rightarrow Add_n([b_1|x_1],[b_2|x_2],b) = [b_3|Add_n(x_1,x_2,b_4)] \end{array}$$

The next step is to define the structure of a one-bit adder circuit, as given in the text. Let $Add_{1}Circuit(c)$ be true of any circuit that has the appropriate components and connections:

$$\begin{array}{lll} \forall\,c\; Add_{1}Circuit(c) \Leftrightarrow \\ \;\;\;\exists\,x_1,x_2,a_1,a_2,o_1\; Type(x_1) = Type(x_2) = XOR \\ \;\;\;\;\;\;{}\land Type(a_1) = Type(a_2) = AND \land Type(o_1) = OR \\ \;\;\;\;\;\;{}\land Connected(Out(1,x_1),In(1,x_2)) \land Connected(In(1,c),In(1,x_1)) \\ \;\;\;\;\;\;{}\land Connected(Out(1,x_1),In(2,a_2)) \land Connected(In(1,c),In(1,a_1)) \\ \;\;\;\;\;\;{}\land Connected(Out(1,a_2),In(1,o_1)) \land Connected(In(2,c),In(2,x_1)) \\ \;\;\;\;\;\;{}\land Connected(Out(1,a_1),In(2,o_1)) \land Connected(In(2,c),In(2,a_1)) \\ \;\;\;\;\;\;{}\land Connected(Out(1,x_2),Out(1,c))\land Connected(In(3,c),In(2,x_2)) \\ \;\;\;\;\;\;{}\land Connected(Out(1,o_1),Out(2,c))\land Connected(In(3,c),In(1,a_2)) \end{array}$$

Notice that this allows the circuit to have additional gates and connections, but they won't stop it from doing addition.

Now we define what we mean by an $n$-bit adder circuit, following the design of the four-bit adder in the figure of the question. We will need to be careful, because an $n$-bit adder is not just an $n-1$-bit adder plus a one-bit adder; we have to connect the overflow bit of the $n-1$-bit adder to the carry-bit input of the one-bit adder. We begin with the base case, where $n= 0$:

$$\begin{array}{lll} \forall\,c\; Add_{n}Circuit(c,0) \Leftrightarrow \\ Signal(Out(1,c))= 0 \end{array}$$

Now, for the recursive case we connect the "overflow" output of the $n-1$-bit circuit as the carry bit for the last bit:

$$\begin{array}{lll} \forall\,c,n\; n\gt 0 \Rightarrow [Add_{n}Circuit(c,n) \Leftrightarrow \\ \;\;\;\exists\,c_2,d\; Add_{n}Circuit(c_2,n-1) \land Add_{1}Circuit(d)\\ \;\;\;\;\;\;{}\land \forall\,m\; (m\gt 0) \land (m\lt 2n-1) \Rightarrow In(m,c)= In(m,c_2)\\ \;\;\;\;\;\;{}\land \forall\,m\; (m\gt 0) \land (m\lt n) \Rightarrow Out(m,c)= Out(m,c_2)\\ \;\;\;\;\;\;{}\land Connected(Out(n,c_2),In(3,d))\\ \;\;\;\;\;\;{}\land Connected(In(2n-1,c),In(1,d)) \land Connected(In(2n,c),In(2,d))\\ \;\;\;\;\;\;{}\land Connected(Out(1,d),Out(n,c)) \land Connected(Out(2,d),Out(n+1,c)) \end{array}$$

Now, to verify that a one-bit adder *circuit* actually adds correctly, we ask whether, given any setting of the inputs, the outputs equal the sum of the inputs:

$$\begin{array}{lll} \forall\,c\; Add_1Circuit(c) \Rightarrow \\ \;\;\;\forall\,i_1,i_2,i_3\; Signal(In(1,c))= i_1 \land Signal(In(2,c))= i_2 \land Signal(In(3,c))= i_3\\ \;\;\;\;\;\;{}\Rightarrow Add_1(i_1,i_2,i_3) = [Signal(Out(1,c)),Signal(Out(2,c))] \end{array}$$

If this sentence is entailed by the KB, then every circuit with the $Add_1Circuit$ design is in fact an adder. The query for the $n$-bit can be written as

$$\begin{array}{lll} \forall\,c,n\; Add_{n}Circuit(c,n) \Rightarrow \\ \;\;\;\forall\,x_1,x_2,y\; InterleavedInputBits(x_1,x_2,c) \land OutputBits(y,c)\\ \;\;\;\;\;\;{}\Rightarrow Add_n(x_1,x_2,0) = y \end{array}$$

where $InterleavedInputBits$ and $OutputBits$ are defined appropriately to map bit sequences to the actual terminals of the circuit. [*Note*: this logical formulation has not been tested in a theorem prover and we hesitate to vouch for its correctness.]
