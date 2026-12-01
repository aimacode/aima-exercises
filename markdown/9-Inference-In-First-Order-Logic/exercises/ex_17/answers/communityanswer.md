The knowledge base of the crime problem contains, in this order: $American(x) \land Weapon(y) \land Sells(x, y, z) \land Hostile(z) \Rightarrow Criminal(x)$; $Owns(Nono, M_1)$; $Missile(M_1)$; $Missile(x) \land Owns(Nono, x) \Rightarrow Sells(West, x, Nono)$; $Missile(x) \Rightarrow Weapon(x)$; $Enemy(x, America) \Rightarrow Hostile(x)$; $American(West)$; $Enemy(Nono, America)$.

FOL-BC-ASK on the query $Criminal(x)$ goes through the following values of $goals$ (with the current substitution applied; an empty list means that the conjunction has been proved):

1. $[American(x), Weapon(y), Sells(x, y, z), Hostile(z)]$, from the first rule;
2. $[\,]$ for $American(x)$, solved by the fact $American(West)$, which binds $x/West$;
3. $[Weapon(y), Sells(West, y, z), Hostile(z)]$;
4. $[Missile(y)]$, from the rule $Missile(x) \Rightarrow Weapon(x)$, and $[\,]$ when $Missile(M_1)$ binds $y/M_1$;
5. $[Sells(West, M_1, z), Hostile(z)]$;
6. $[Missile(M_1), Owns(Nono, M_1)]$, from the rule for $Sells$, which binds $z/Nono$; then $[\,]$ for $Missile(M_1)$, $[Owns(Nono, M_1)]$, and $[\,]$ for the fact $Owns(Nono, M_1)$;
7. $[Hostile(Nono)]$;
8. $[Enemy(Nono, America)]$, from the rule for $Hostile$, and $[\,]$ for the fact $Enemy(Nono, America)$.

The answer is $x = West$. Arranged as a tree, these goals give the proof tree of the book: the root $Criminal(West)$ has the four children $American(West)$, $Weapon(M_1)$, $Sells(West, M_1, Nono)$ and $Hostile(Nono)$; $Weapon(M_1)$ has the child $Missile(M_1)$, $Sells(West, M_1, Nono)$ has the children $Missile(M_1)$ and $Owns(Nono, M_1)$, and $Hostile(Nono)$ has the child $Enemy(Nono, America)$, and all the leaves are facts. No goal fails, since each goal matches only one fact or rule whose subgoals succeed.
