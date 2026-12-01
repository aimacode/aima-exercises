Vocabulary:

- $\mathit{Person}(x)$: $x$ is a person;
- $\mathit{Mother}(x)$, $\mathit{Father}(x)$: functions denoting the biological mother and father of person $x$;
- $\mathit{DNA}(x)$: a function denoting the genome of person $x$, i.e., the abstract sequence of nucleotides (an information object, not the physical molecules, of which every cell has a copy), so that two people have the same DNA when their sequences are equal;
- $\mathit{DerivedFrom}(d, d_1, d_2)$: genome $d$ is obtained from genomes $d_1$ and $d_2$ by the biological process of inheritance (half of the chromosomes from each, after recombination, with possible mutations).

Then

$$
\forall\,x, y\ \ \mathit{Person}(x) \land \mathit{Person}(y) \land x \ne y \Rightarrow \mathit{DNA}(x) \ne \mathit{DNA}(y),
$$

$$
\forall\,x\ \ \mathit{Person}(x) \Rightarrow \mathit{DerivedFrom}\bigl(\mathit{DNA}(x), \mathit{DNA}(\mathit{Mother}(x)), \mathit{DNA}(\mathit{Father}(x))\bigr).
$$

Uniqueness is expressed as a relation between different people (the function $\mathit{DNA}$ is injective on persons), as the hint suggests. As a statement about the real world the first sentence is false, since identical twins have the same genome; to be accurate one would add $\lnot\mathit{IdenticalTwins}(x,y)$ to its premise.
