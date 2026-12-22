

Consider the sequence of graphs in Figure 1 and the application of variable elimination to each in order to compute $\mathbf{P}(X)$. For each, regardless of the elimination ordering, the largest factor produced in computing $\mathbf{P}(X)$ will have a table with $2^2$ entries, assuming that all variables are Boolean.<br>

Now draw a sequence of graphs such that, if you used the best elimination ordering for each graph, the largest factor table produced in variable elimination would have a constant number of entries, but if you used the worst elimination ordering for each graph, the number of entries in the largest factor table would grow exponentially as you move down the sequence. Provide (i) the sequence of graphs, (ii) the sequence of queries for which variable elimination is done, (iii) the best ordering, (iv) the worst ordering.

<figure id="seqe-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/sp12_final_seq.svg" alt="sp12_final_seq" style="width:80%">
  <figcaption><center><b>Figure 1: A Bayesian network for Exercise <a class="exerciseRef" title="" href="#">13.SEQE</a>.</b></center></figcaption>
</figure>
