

Consider doing inference in an $m \times n$ lattice Bayes net, as shown in Figure 1. The network consists of $mn$ binary variables $V_{i,j}$, and you have observed that $V_{m,n} = +v_{m,n}$.<br>

You wish to calculate $P(V_{1,1}\,|\, +v_{m,n})$ using variable elimination. To maximize computational efficiency, you wish to use a variable elimination ordering for which the size of the largest generated factor is as small as possible.<br>

1.  First consider the special case where $m=4$ and $n=5$. What is the optimal elimination order?<br>

2.  Now consider the general case (assume $m\gt 2$ and $n\gt 2$). What is the size of the largest factor generated under the most efficient elimination ordering?<br>

<figure id="latt-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/fa17_midterm2_bayes_net_lattice.svg" alt="fa17_midterm2_bayes_net_lattice" style="width:50%">
  <figcaption><center><b>Figure 1: A Bayes network for Exercise <a class="exerciseRef" title="" href="#">13.LATT</a>.</b></center></figcaption>
</figure>
