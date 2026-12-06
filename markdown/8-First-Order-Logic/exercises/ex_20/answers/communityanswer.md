The chapter mentions the constant $\mathit{Nil}$, the functions $\mathit{Cons}$, $\mathit{Append}$, $\mathit{First}$, $\mathit{Rest}$, and the predicates $\mathit{Find}$ and $\mathit{List}$. Following the set axioms:

1. The only lists are the empty list and those built by adding an element in front of a list:

$$\forall l \ \mathit{List}(l) \Leftrightarrow (l = \mathit{Nil}) \lor (\exists x, l_2 \ \mathit{List}(l_2) \land l = \mathit{Cons}(x, l_2)) .$$

2. The empty list cannot be decomposed:

$$\lnot \exists x, l \ \mathit{Cons}(x, l) = \mathit{Nil} .$$

3. Two nonempty lists are equal iff their first elements and their rests are equal (unlike sets, order and repetitions matter):

$$\forall x_1, x_2, l_1, l_2 \ \mathit{Cons}(x_1, l_1) = \mathit{Cons}(x_2, l_2) \Leftrightarrow (x_1 = x_2 \land l_1 = l_2) .$$

4. $\mathit{First}$ and $\mathit{Rest}$ take a nonempty list apart:

$$\forall x, l \ \mathit{First}(\mathit{Cons}(x, l)) = x , \qquad \forall x, l \ \mathit{Rest}(\mathit{Cons}(x, l)) = l .$$

5. $\mathit{Append}$ is defined by recursion on its first argument:

$$\forall l \ \mathit{List}(l) \Rightarrow \mathit{Append}(\mathit{Nil}, l) = l ,$$

$$\forall x, l_1, l_2 \ \mathit{List}(l_1) \land \mathit{List}(l_2) \Rightarrow \mathit{Append}(\mathit{Cons}(x, l_1), l_2) = \mathit{Cons}(x, \mathit{Append}(l_1, l_2)) .$$

6. $x$ occurs in a list iff it is its first element or it occurs in the rest:

$$\forall x, l \ \mathit{Find}(x, l) \Leftrightarrow \exists y, l_2 \ (l = \mathit{Cons}(y, l_2) \land (x = y \lor \mathit{Find}(x, l_2))) .$$

By axiom 2 this implies $\forall x \ \lnot \mathit{Find}(x, \mathit{Nil})$.

The syntactic sugar of the chapter is $[\ ] = \mathit{Nil}$, $[x] = \mathit{Cons}(x, \mathit{Nil})$, $[A, B, C] = \mathit{Cons}(A, \mathit{Cons}(B, \mathit{Cons}(C, \mathit{Nil})))$.
