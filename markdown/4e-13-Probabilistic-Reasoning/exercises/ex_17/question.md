

1.  Consider the Bayes net in Figure 1.<br>

    1.  Given B, what variable(s) is E guaranteed to be independent of?<br>

    2.  Given B and F, what variable(s) is G guaranteed to be independent of?<br>

2.  Now we'd like to formulate d-separation as a search problem. Specifically, you're given a variable X and a variable Y, a Bayes net G, and a set of observed variables E. You're also given $E^+$, which is the set of variables that are the parents or ancestors of evidence variables. Given this information, define a search problem that finds Y if X and Y are not d-separated, and does not find a goal otherwise. You may find the notation $W \to U \in G$ meaning "an arc from $W$ to $U$ is in the Bayes net" helpful. A full credit solution will have a minimal state space.<br>

3.  Give a non-trivial consistent heuristic for this problem.<br>

<figure id="desp-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/fa10_final_dsep.png" alt="fa10_final_dsep" style="width:45%">
  <figcaption><center><b>Figure 1: Figure for Exercise <a class="exerciseRef" title="" href="#">13.DESP</a>.</b></center></figcaption>
</figure>
