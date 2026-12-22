

Consider the subsumption lattices shown
in Figure <a class="insideBookFigRef" target="_blank" href="https://aimacode.github.io/aima-exercises/figures/subsumption-lattice-figure.png">subsumption-lattice-figure</a>
(page <a class="pageRef" title="" href="#">subsumption-lattice-figure</a>).<br>

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/subsumption-lattice-figure.png" alt="subsumption-lattice-figure" style="max-width:70%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/subsumption-lattice-figure.png">subsumption-lattice-figure</a></small></figcaption>
</figure>

1.  Construct the lattice for the sentence
    ${\mathit{Employs}}({\mathit{Mother}}({\mathit{John}}),{\mathit{Father}}({\mathit{Richard}}))$.<br>

2.  Construct the lattice for the sentence ${\mathit{Employs}}({\mathit{IBM}},y)$
    (“Everyone works for IBM”). Remember to include every kind of query
    that unifies with the sentence.<br>

3.  Assume that STORE indexes each sentence under every node in its
    subsumption lattice. Explain how FETCH should work when some of these
    sentences contain variables; use as examples the sentences in (a)
    and (b) and the query ${\mathit{Employs}}(x,{\mathit{Father}}(x))$.
