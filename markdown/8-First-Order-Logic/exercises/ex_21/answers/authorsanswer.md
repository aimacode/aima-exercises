There are several problems with the proposed definition. It allows one to prove, say, $Adjacent([1,1],[1,2])$ but not $Adjacent([1,2],[1,1])$; so we need an additional symmetry axiom. It does not allow one to prove that $Adjacent([1,1],[1,3])$ is false, so it needs to be written as

$$\forall\,s_1,s_2\; \mathit{Adjacent}(s_1,s_2) \Leftrightarrow \ldots$$

Finally, it does not work at the boundaries of the world, so some extra conditions must be added.
