The answer ("no") follows from general facts about time, death and hearing, without knowing the dates (Napoleon died in 1821, Wellington in 1852).

**Vocabulary.** $\mathit{Death}(x)$ is the event of $x$'s death and $\mathit{Time}(e)$ the time at which event $e$ occurs; $\mathit{HeardAbout}(p, e, t)$ means that person $p$ heard about event $e$ at time $t$; $\mathit{Alive}(p, t)$; $\lt$ is the ordering of times.

**Axioms.**

1. One can hear about an event only after it has happened and only while alive:
$$\forall p, e, t \ \mathit{HeardAbout}(p, e, t) \Rightarrow \mathit{Time}(e) \leq t \land \mathit{Alive}(p, t) .$$
2. Nobody is alive at or after the time of his death:
$$\forall p, t \ \mathit{Alive}(p, t) \Rightarrow t \lt \mathit{Time}(\mathit{Death}(p)) .$$
3. $\lt$ is a strict order and $\leq$ its reflexive closure:
$$\forall t \ \lnot (t \lt t), \qquad \forall t_1, t_2, t_3 \ t_1 \leq t_2 \land t_2 \lt t_3 \Rightarrow t_1 \lt t_3 .$$

**Fact.** $\exists t \ \mathit{HeardAbout}(\mathit{Wellington}, \mathit{Death}(\mathit{Napoleon}), t)$.

**Query.** $\exists t' \ \mathit{HeardAbout}(\mathit{Napoleon}, \mathit{Death}(\mathit{Wellington}), t')$?

**Derivation.** Write $D_N = \mathit{Time}(\mathit{Death}(\mathit{Napoleon}))$ and $D_W = \mathit{Time}(\mathit{Death}(\mathit{Wellington}))$. From the fact and axioms 1 and 2, $D_N \leq t$ and $t \lt D_W$, so $D_N \lt D_W$ by axiom 3: Napoleon died first. If Napoleon had heard about Wellington's death at some $t'$, the same axioms would give $D_W \leq t'$ and $t' \lt D_N$, hence $D_W \lt D_N$. Then $D_N \lt D_W$ and $D_W \lt D_N$ give $D_N \lt D_N$ (axiom 3, with $\lt$ implying $\leq$), contradicting irreflexivity. So the KB entails
$$\lnot \exists t' \ \mathit{HeardAbout}(\mathit{Napoleon}, \mathit{Death}(\mathit{Wellington}), t') ,$$
and the answer is no. (One also needs $\forall t_1, t_2 \ t_1 \lt t_2 \Rightarrow t_1 \leq t_2$, part of the definition of $\leq$.)
