With "mortal" meaning "not immortal", the statements are

$$\mathit{Mythical} \Rightarrow \mathit{Immortal}$$

$$\lnot \mathit{Mythical} \Rightarrow (\lnot \mathit{Immortal} \land \mathit{Mammal})$$

$$(\mathit{Immortal} \lor \mathit{Mammal}) \Rightarrow \mathit{Horned}$$

$$\mathit{Horned} \Rightarrow \mathit{Magical}$$

**Mythical: cannot be proved.** The model $\mathit{Mythical} = \mathit{Immortal} = false$, $\mathit{Mammal} = \mathit{Horned} = \mathit{Magical} = true$ satisfies all four sentences, so the KB does not entail $\mathit{Mythical}$. Its negation is not entailed either: $\mathit{Mythical} = \mathit{Immortal} = \mathit{Horned} = \mathit{Magical} = true$ (any value of $\mathit{Mammal}$) is also a model.

**Horned: yes.** By cases: if the unicorn is mythical it is immortal; if it is not, it is a mammal. Either way $\mathit{Immortal} \lor \mathit{Mammal}$ holds, hence $\mathit{Horned}$. With resolution, the CNF of the KB contains $\lnot \mathit{Mythical} \lor \mathit{Immortal}$, $\mathit{Mythical} \lor \mathit{Mammal}$, $\lnot \mathit{Immortal} \lor \mathit{Horned}$, $\lnot \mathit{Mammal} \lor \mathit{Horned}$. Adding the negated goal $\lnot \mathit{Horned}$:

1. $\lnot \mathit{Horned}$ and $\lnot \mathit{Immortal} \lor \mathit{Horned}$ give $\lnot \mathit{Immortal}$;
2. $\lnot \mathit{Horned}$ and $\lnot \mathit{Mammal} \lor \mathit{Horned}$ give $\lnot \mathit{Mammal}$;
3. $\lnot \mathit{Immortal}$ and $\lnot \mathit{Mythical} \lor \mathit{Immortal}$ give $\lnot \mathit{Mythical}$;
4. $\lnot \mathit{Mammal}$ and $\mathit{Mythical} \lor \mathit{Mammal}$ give $\mathit{Mythical}$;
5. $\mathit{Mythical}$ and $\lnot \mathit{Mythical}$ give the empty clause.

**Magical: yes**, by Modus Ponens from $\mathit{Horned}$ and $\mathit{Horned} \Rightarrow \mathit{Magical}$.
