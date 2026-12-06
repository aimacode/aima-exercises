I take the subset of the family tree made of Elizabeth and Philip, their children Anne and Andrew with their spouses Mark and Sarah, and the grandchildren Peter, Zara, Beatrice and Eugenie, i.e., the 10 people related by the 12 facts

$$Parent(Elizabeth,Anne),\ Parent(Elizabeth,Andrew),\ Parent(Philip,Anne),\ Parent(Philip,Andrew),$$

$$Parent(Anne,Peter),\ Parent(Anne,Zara),\ Parent(Mark,Peter),\ Parent(Mark,Zara),$$

$$Parent(Andrew,Beatrice),\ Parent(Andrew,Eugenie),\ Parent(Sarah,Beatrice),\ Parent(Sarah,Eugenie)\;.$$

Of the ordered pairs, the positive examples of $Ancestor(x,y)$ are the 20 pairs in which $y$ descends from $x$ (the 12 parent pairs and the 8 pairs grandparent-grandchild), and the negative examples are the other 80 ordered pairs of the 10 people (the pairs with $x = y$ included). As in the chapter, the gain of a literal $L$ added to a clause $R$ is

$$Gain(R,L) = t \left( \log_2 \frac{p_1}{p_1+n_1} - \log_2 \frac{p_0}{p_0+n_0} \right),$$

where $p_0$, $n_0$ are the positive and negative bindings of $R$, $p_1$, $n_1$ those of $R$ extended with $L$, and $t$ is the number of positive bindings of $R$ that still have an extension.

FOIL starts the first clause from the empty body ($p_0 = 20$, $n_0 = 80$). Its best literal is $Parent(x,y)$, which keeps the 12 parent pairs and no negative example, with gain $12\,(0 - \log_2 0.2) = 27.86$, while a literal with a new variable, such as $Parent(x,z)$, only reaches 14.74. Hence the first clause is

$$Ancestor(x,y) \Leftarrow Parent(x,y)\;,$$

and the 12 positive examples it covers are removed (and added to the knowledge base as $Ancestor$ facts, which lets the target predicate be used recursively). For the second clause $p_0 = 8$ (the grandparent pairs) and $n_0 = 80$, and four literals tie with gain $8\,(\log_2 \frac{16}{96} - \log_2 \frac{8}{88}) = 7.00$: $Parent(x,z)$, $Parent(z,y)$, $Ancestor(x,z)$ and $Ancestor(z,y)$ (the last two coincide with the first two on the known $Ancestor$ facts). If FOIL picks $Ancestor(z,y)$ (or $Parent(z,y)$), the literal $Ancestor(x,z)$ (or $Parent(x,z)$) then removes all the negative bindings. This gives the recursive definition

$$Ancestor(x,y) \Leftarrow Ancestor(x,z) \land Ancestor(z,y)\;,$$

which together with the first clause defines the transitive closure of $Parent$. If it picks $Parent(x,z)$, instead, the 16 bindings $(x,y,z)$ with $z$ a child of $x$ face 80 negative ones. Here $Parent(z,y)$, which leaves 8 positive bindings and no negative, has gain $8 \log_2 6 = 20.68$, while $Parent(z,w)$, which keeps all the 16 positive bindings (doubled to 32, as each of Anne and Andrew has two children) against 32 negative ones, has gain $16\,(\log_2 \frac{1}{2} + \log_2 6) = 25.36$ and is preferred. After it, $Parent(u,y)$ removes the remaining negative bindings (gain 32), and the clause is

$$Ancestor(x,y) \Leftarrow Parent(x,z) \land Parent(z,w) \land Parent(u,y)\;,$$

which on this three-generation tree covers the 8 grandparent pairs and no other ("$x$ is a grandparent and $y$ has a parent") but is of course not a definition of $Ancestor$ (it fails on a deeper tree). In fact, the gain rewards a literal that multiplies the positive bindings, and on so few examples this is enough to beat the literal that excludes all the negatives at once.

In aima-python, `FOILContainer.foil` breaks the tie of the second clause in the order in which `new_literals` generates the candidates, which does not depend on the run and puts $Ancestor(x,z)$ first. Since the known $Ancestor$ facts are the parent pairs, the search then follows the second outcome with $Ancestor$ in place of $Parent$ in each literal, and the learned clause is

$$Ancestor(x,y) \Leftarrow Ancestor(x,z) \land Ancestor(z,w) \land Ancestor(u,y)\;.$$

Together with the first clause it derives the 20 positive pairs and none of the negative ones.
