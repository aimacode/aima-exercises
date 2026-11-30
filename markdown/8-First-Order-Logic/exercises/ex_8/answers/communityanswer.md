In an empty domain every universally quantified sentence is (vacuously) true and every existentially quantified sentence is false. A model with a constant symbol cannot have an empty domain, because the constant must denote something, so the examples must be constant-free.

**Example 1.** $\exists x \ x = x$ ("something exists"). It is valid in the standard semantics and false in the empty model.

**Example 2.** $(\forall x \ P(x)) \Rightarrow (\exists x \ P(x))$. In the standard semantics, if everything is $P$, the domain contains at least one object, which is $P$. In the empty model the antecedent is true and the consequent false.

(Similarly, $\exists x \ P(x) \lor \lnot P(x)$ is valid only in the standard semantics.)

**Which is more intuitive.** For example 1 the new semantics seems more natural: that something exists is a fact about the world, not a truth of logic. For example 2 it matches ordinary usage too: "all the unicorns in this room are white" does not commit the speaker to there being any unicorn, as the traditional syllogism "all $P$ are $Q$, so some $P$ is $Q$" wrongly did. On the other hand, the standard semantics keeps inference simpler: the step from $\forall x \ P(x)$ to $\exists x \ P(x)$, or to $P(c)$ for a new constant $c$, used in Skolemization and in proofs, is unsound in an empty domain, so allowing empty domains complicates the proof systems while gaining little in practice, since knowledge bases almost always mention some object. This is a judgment call; logics that allow empty domains ("free" or "inclusive" logics) exist but are rarely used in AI.
