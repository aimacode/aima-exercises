The sentences of Exercise 9.7, in order, are: $Horse(Bluebeard)$; $Parent(Bluebeard, Charlie)$; $Horse(x) \Rightarrow Mammal(x)$, $Cow(x) \Rightarrow Mammal(x)$, $Pig(x) \Rightarrow Mammal(x)$; $Offspring(x, y) \land Horse(y) \Rightarrow Horse(x)$; $Offspring(x, y) \Rightarrow Parent(y, x)$; $Parent(x, y) \Rightarrow Offspring(y, x)$; and $Mammal(x) \Rightarrow Parent(G(x), x)$, where $G$ is the Skolem function of "every mammal has a parent".

**a.** The proof tree of the query $Horse(h)$ develops as follows (each indented line is a subgoal of the line above):

- $Horse(h)$
  - matches the fact $Horse(Bluebeard)$: first answer, $h = Bluebeard$;
  - matches the rule $Offspring(h, y) \land Horse(y) \Rightarrow Horse(h)$:
    - $Offspring(h, y)$, by the rule $Parent(y, h) \Rightarrow Offspring(h, y)$:
      - $Parent(y, h)$ matches the fact $Parent(Bluebeard, Charlie)$, with $y = Bluebeard$, $h = Charlie$;
    - $Horse(Bluebeard)$ matches the fact: second answer, $h = Charlie$;
    - on backtracking, $Parent(y, h)$ is tried with the rule $Offspring(h, y) \Rightarrow Parent(y, h)$, whose subgoal $Offspring(h, y)$ repeats the goal that this rule was called to prove, and with $Mammal(h) \Rightarrow Parent(G(h), h)$, whose subgoal $Mammal(h)$ leads to $Horse(h)$ again; both branches repeat goals already on the path, and the search never ends.

**b.** The domain is full of cycles: $Offspring$ and $Parent$ are defined in terms of each other, $Horse$ is defined in terms of $Horse$, and $Mammal$ leads back to $Horse$ through $Parent$. A depth-first backward chainer therefore goes into an infinite loop after the first answers, without ever proving that there are no others.

**c.** Exactly two: $Bluebeard$, which is a horse by fact, and $Charlie$, the offspring of a horse. The Skolem terms $G(x)$ are parents of mammals, but nothing says that they are horses (the parent of a horse need not be a horse in these sentences), so they give no further answers.

**d.** One can avoid the infinite loops by remembering the subgoals: a subgoal that is identical (up to the renaming of its variables) to one of its ancestors is not expanded again, and the answers found for a subgoal are stored and reused instead of being recomputed (memoization, or tabling, as in Smith, Genesereth and Ginsberg's analysis of recursive inference, and as in XSB Prolog). Alternatively, forward chaining reaches a fixed point on these sentences, since no rule produces a new $Horse$ fact after $Horse(Charlie)$, and it finds both answers and only them.
