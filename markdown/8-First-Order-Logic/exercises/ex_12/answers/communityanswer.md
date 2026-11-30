The codes are those of the question: (1) correct, (2) syntactically invalid, (3) valid but with the wrong meaning.

**1. Every cat loves its mother or father.**

1. (2): $\mathit{Mother}(x) \lor \mathit{Father}(x)$ applies $\lor$ to terms, so it is not a term.
2. (1): it is $\forall x \ \mathit{Cat}(x) \Rightarrow (\mathit{Loves}(x, \mathit{Mother}(x)) \lor \mathit{Loves}(x, \mathit{Father}(x)))$.
3. (3): with $\land$ it says that everything is a cat.

**2. Every dog who loves one of its brothers is happy.**

1. (1).
2. (1): equivalent to the first, because $\forall y \ (A(y) \Rightarrow B)$ is equivalent to $(\exists y \ A(y)) \Rightarrow B$ when $y$ does not occur in $B$.
3. (3): it makes happy only the dogs that love exactly their brothers (all of them and nobody else), and says nothing about a dog that loves one brother and also someone else.

**3. No dog bites a child of its owner.**

1. (3): here $\mathit{Child}$ is a function, so the sentence assumes that the owner has exactly one child and only protects that child. (In the vocabulary of the other candidates, where $\mathit{Child}$ is a binary predicate, it would be syntactically invalid.)
2. (1).
3. (1).
4. (3): $\lnot \exists x \ (A \Rightarrow B)$ is $\forall x \ (A \land \lnot B)$, so it says that everything is a dog.

**4. Everyone's zip code within a state has the same first digit.**

1. (1).
2. (2): $z_1$ is bound by the $\exists$ inside the antecedent and occurs free in the consequent, so the formula is not a sentence. (Even with the scope fixed, the $\land$ before $\mathit{Digit}$ would make it say that everyone lives in $s$.)
3. (2): $\mathit{Zip}(x) = \mathit{Zip}(y)$ is a sentence used as an argument of the function $\mathit{Digit}$.
4. (1).
