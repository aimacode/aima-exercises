**a.** Initial state: No regions colored.

Goal test: All regions colored, and no two adjacent regions have the same color.

Successor function: Assign a color to a region.

Cost function: Number of assignments.

**b.** Initial state: As described in the text.

Goal test: Monkey has bananas.

Successor function: Hop on crate; Hop off crate; Push crate from one spot to another; Walk from one spot to another; grab bananas (if standing on crate).

Cost function: Number of actions.

**c.** Initial state: considering all input records.

Goal test: considering a single record, and it gives "illegal input" message.

Successor function: run again on the first half of the records; run again on the second half of the records.

Cost function: Number of runs.

Note: This is a **contingency problem**; you need to see whether a run gives an error message or not to decide what to do next.

**d.** Initial state: jugs have values $[0, 0, 0]$.

Goal test: some jug contains exactly 1 gallon.

Successor function: given values $[x, y, z]$, generate $[12, y, z]$, $[x, 8, z]$, $[x, y, 3]$ (by filling); $[0, y, z]$, $[x, 0, z]$, $[x, y, 0]$ (by emptying); or for any two jugs with current values $x$ and $y$, pour $y$ into $x$; this changes the jug with $x$ to the minimum of $x+y$ and the capacity of the jug, and decrements the jug with $y$ by the amount gained by the first jug.

Cost function: Number of actions.
