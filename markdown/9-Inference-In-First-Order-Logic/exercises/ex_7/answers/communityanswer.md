Each sentence becomes one or more definite clauses (atoms or implications from a conjunction of atoms to one atom, variables implicitly universally quantified):

1. $Horse(x) \Rightarrow Mammal(x)$, $\;Cow(x) \Rightarrow Mammal(x)$, $\;Pig(x) \Rightarrow Mammal(x)$.
2. $Offspring(x,y) \land Horse(y) \Rightarrow Horse(x)$.
3. $Horse(Bluebeard)$.
4. $Parent(Bluebeard,Charlie)$.
5. $Offspring(x,y) \Rightarrow Parent(y,x)$ and $Parent(x,y) \Rightarrow Offspring(y,x)$.
6. $Mammal(x) \Rightarrow Parent(G(x),x)$, where $G$ is a Skolem function naming a parent of $x$ (the existential "has a parent" cannot appear otherwise in a definite clause).
