

For the Bayes net shown in Figure 1, consider the query $P(A | h)$, and the variable elimination ordering $B, E, C, F, D$.<br>

1.  Before any variable is eliminated, the factors are $P(A)$, $P(B)$, $P(C)$, $P(D|A)$, $P(E|B)$, $P(F|C)$, and $P(h | D, E, F)$. Eliminating $B$ generates the factor $f_1(E)$ and leaves the factors $P(A)$, $P(C)$, $P(D|A)$, $P(F|C)$, $P(h | D, E, F)$, and $f_1(E)$. For each of the following steps ($E$, $C$, $F$, $D$), give the factor generated and the factors that remain.<br>

2.  Which is the largest factor generated? Assuming all variables are binary, how many entries does the corresponding table have?<br>

<figure id="bpah-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/sp12_final_bayes-net-ve.svg" alt="sp12_final_bayes-net-ve" style="width:40%">
  <figcaption><center><b>Figure 1: A Bayes network for Exercise <a class="exerciseRef" title="" href="#">13.BPAH</a>.</b></center></figcaption>
</figure>
