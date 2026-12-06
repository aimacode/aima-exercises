The man is the speaker's son.

Write $Me$ for the speaker and $M$ for the man, and use the family axioms: a father is a male parent, a son is a male child ($Child(c,p) \Leftrightarrow Parent(p,c)$), and

$$Sibling(x,y) \Leftrightarrow x \neq y \land \exists\,p\;Parent(p,x) \land Parent(p,y).$$

The riddle gives

1. $\lnot\exists\,s\;Sibling(s,Me)$ ("brothers and sisters have I none");
2. $Father(f,M)$ and $Son(f,g)$, where $Father(g,Me)$ ("that man's father is my father's son").

From 2, $f$ is a child of $g$, i.e., $Parent(g,f)$, and $Parent(g,Me)$. Suppose $f \neq Me$; then the definition of $Sibling$ gives $Sibling(f,Me)$, contradicting 1. Hence $f = Me$ (in resolution terms, the clause $f = Me \lor Sibling(f,Me)$ resolves with $\lnot Sibling(f,Me)$). Substituting into $Father(f,M)$ gives $Father(Me,M)$, i.e., $Parent(Me,M)$, and since the man is male, $Son(M,Me)$.

The riddle is hard for people because the key step is negative: one has to use the absence of siblings to force an equality ($f = Me$), i.e., to reason by contradiction or by cases on equality, instead of following a chain of positive kinship links. The double "father" and the third-person reference to oneself ("my father's son" is really "me") add to the confusion, since one naturally reads "my father's son" as some other person.
