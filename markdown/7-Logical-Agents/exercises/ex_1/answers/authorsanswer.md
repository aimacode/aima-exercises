To save space, we'll show the list of models as a table rather than a collection of diagrams. There are eight possible combinations of pits in the three squares, and four possibilities for the wumpus location (including nowhere). Propositions not listed as true on a given line are assumed false, and only $true$ entries are shown in the table.

| Model | $KB$ | $\alpha_2$ | $\alpha_3$ |
|---|---|---|---|
| (none) |  | $true$ |  |
| $P_{1,3}$ |  | $true$ |  |
| $P_{2,2}$ |  |  |  |
| $P_{3,1}$ |  | $true$ |  |
| $P_{1,3}$, $P_{2,2}$ |  |  |  |
| $P_{2,2}$, $P_{3,1}$ |  |  |  |
| $P_{3,1}$, $P_{1,3}$ |  | $true$ |  |
| $P_{1,3}$, $P_{3,1}$, $P_{2,2}$ |  |  |  |
| $W_{1,3}$ |  | $true$ | $true$ |
| $W_{1,3}$, $P_{1,3}$ |  | $true$ | $true$ |
| $W_{1,3}$, $P_{2,2}$ |  |  | $true$ |
| $W_{1,3}$, $P_{3,1}$ | $true$ | $true$ | $true$ |
| $W_{1,3}$, $P_{1,3}$, $P_{2,2}$ |  |  | $true$ |
| $W_{1,3}$, $P_{2,2}$, $P_{3,1}$ |  |  | $true$ |
| $W_{1,3}$, $P_{3,1}$, $P_{1,3}$ |  | $true$ | $true$ |
| $W_{1,3}$, $P_{1,3}$, $P_{3,1}$, $P_{2,2}$ |  |  | $true$ |
| $W_{3,1}$ |  | $true$ |  |
| $W_{3,1}$, $P_{1,3}$ |  | $true$ |  |
| $W_{3,1}$, $P_{2,2}$ |  |  |  |
| $W_{3,1}$, $P_{3,1}$ |  | $true$ |  |
| $W_{3,1}$, $P_{1,3}$, $P_{2,2}$ |  |  |  |
| $W_{3,1}$, $P_{2,2}$, $P_{3,1}$ |  |  |  |
| $W_{3,1}$, $P_{3,1}$, $P_{1,3}$ |  | $true$ |  |
| $W_{3,1}$, $P_{1,3}$, $P_{3,1}$, $P_{2,2}$ |  |  |  |
| $W_{2,2}$ |  | $true$ |  |
| $W_{2,2}$, $P_{1,3}$ |  | $true$ |  |
| $W_{2,2}$, $P_{2,2}$ |  |  |  |
| $W_{2,2}$, $P_{3,1}$ |  | $true$ |  |
| $W_{2,2}$, $P_{1,3}$, $P_{2,2}$ |  |  |  |
| $W_{2,2}$, $P_{2,2}$, $P_{3,1}$ |  |  |  |
| $W_{2,2}$, $P_{3,1}$, $P_{1,3}$ |  | $true$ |  |
| $W_{2,2}$, $P_{1,3}$, $P_{3,1}$, $P_{2,2}$ |  |  |  |

We can see that $KB \models \alpha_2$ because every line where $KB$ is true also has $\alpha_2$ true. Similarly for $\alpha_3$.
