**a.** Local beam search with $k=1$ keeps only the best successor of the single current state: it is **hill climbing** (steepest ascent).

**b.** With one initial state and no limit on the number of states kept, each step replaces the current set by all its successors: it is **breadth-first search** (each iteration generates one more level of the search tree).

**c.** With $T=0$ the acceptance probability $e^{\Delta E/T}$ of a worsening move is $0$, so only improving moves are accepted; since the successor is picked at random, this is **first-choice hill climbing** (without the termination test it simply stays forever at a local maximum).

**d.** With $T=\infty$ the acceptance probability is $e^{0}=1$ for every move, so every randomly chosen successor is accepted: it is a **random walk**.

**e.** With $N=1$ the only individual is selected as both parents, and crossover of a string with itself returns the same string; what is left is mutation alone, and the child replaces the parent whatever its fitness. The algorithm is therefore a **random walk** in the space of individuals (one mutation per step).
