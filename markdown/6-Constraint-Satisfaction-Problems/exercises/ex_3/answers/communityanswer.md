A *slot* is a maximal horizontal or vertical run of blank squares; two slots *cross* when they share a square.

**a. General search.**
- *States:* partially filled grids, i.e., an assignment of words of the right length to some of the slots, consistent at the crossings.
- *Initial state:* the empty grid. *Goal test:* every slot holds a word.
- *Actions:* choose an unfilled slot and write in it a dictionary word of the right length that agrees with the letters already present at its crossings (and, if desired, is not used elsewhere). *Cost:* irrelevant (all solutions have the same depth), so one looks for any goal.

All solutions are at the same depth (the number of slots) and the space is a tree of bounded depth, so **depth-first search** (i.e., backtracking) is appropriate; breadth-first or A\* would only waste memory. A heuristic is useful to *order* the choices: fill next the most constrained slot (the one with the fewest words compatible with its current letters), and among the words prefer the one that leaves the most candidates to the crossing slots. A heuristic for best-first search could be, e.g., the number of unfilled slots plus a large penalty for any unfilled slot with no compatible word left (a dead end).

Filling **one word at a time** is better than one letter at a time. Letter by letter, the branching factor is $26$ and almost all partial strings are rejected only when a slot is complete, so the search explores a huge number of prefixes that are not words; word by word, every step is a dictionary word and the crossings are checked at once.

**b. CSP.** Two formulations:
- *Variables = slots.* The domain of a slot is the set of dictionary words of its length. For every pair of crossing slots $S_i, S_j$, sharing the $p$-th square of $S_i$ and the $q$-th of $S_j$, there is a binary constraint: the $p$-th letter of $S_i$ equals the $q$-th letter of $S_j$. Optionally, an *Alldiff* constraint on all slots forbids repeated words.
- *Variables = squares.* Each blank square has domain $\{A, \ldots, Z\}$, and for each slot an $n$-ary constraint says that the letters of its squares, in order, form a dictionary word.

Words are the better choice of variables: the constraints are binary, so arc consistency and the standard heuristics apply directly, and the domains (often a few thousand words) shrink quickly when crossing letters are fixed. With letters, all the information is in the high-arity "is a word" constraints, which are expensive to propagate (in effect, one recovers the word formulation by computing for each slot which words remain compatible).

**Which is better?** The CSP formulation with words as variables. It is the same search as in (a) done word by word, but it adds what plain search lacks: MRV (fill the slot with the fewest remaining words), least-constraining-value ordering, forward checking or arc consistency to detect early that some crossing slot has no word left, and intelligent backtracking. These are exactly the heuristics I had to invent by hand in (a), and in the CSP framework they are generic and well tuned.
