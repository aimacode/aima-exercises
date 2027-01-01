

Consider the unbounded version of the regular 2D grid shown in Figure <a class="insideBookFigRef" target="_blank" href="#">graph-separation-property-figure</a>. The
start state is at the origin, (0,0), and the goal state is at $(x,y)$.<br>

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/graph-separation-property-figure.svg" alt="graph-separation-property-figure" style="max-width:70%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/graph-separation-property-figure.svg">graph-separation-property-figure</a></small></figcaption>
</figure>

1.  What is the branching factor $b$ in this state space?<br>

2.  How many distinct states are there at depth $k$ (for $k>0$)?<br>

3.  What is the maximum number of nodes expanded by breadth-first tree
    search?<br>

4.  What is the maximum number of nodes expanded by breadth-first graph
    search?<br>

5.  Is $h = |u-x| + |v-y|$ an admissible heuristic for a state at
    $(u,v)$? Explain.<br>

6.  How many nodes are expanded by A$^*$ graph search using $h$?<br>

7.  Does $h$ remain admissible if some links are removed?<br>

8.  Does $h$ remain admissible if some links are added between
    nonadjacent states?
