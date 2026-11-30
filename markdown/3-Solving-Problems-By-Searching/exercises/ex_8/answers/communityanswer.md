**a.** Let the regions be $R_1, \dots, R_m$, with an adjacency relation given by the map.

- *States:* partial assignments of colors from $\{1,2,3,4\}$ to $R_1, \dots, R_k$, $0 \le k \le m$, in which no two adjacent regions have the same color.
- *Initial state:* the empty assignment.
- *Actions:* $Color(c)$: give color $c$ to the next region $R_{k+1}$; applicable if no region adjacent to $R_{k+1}$ already has color $c$.
- *Transition model:* add $R_{k+1} = c$ to the assignment.
- *Goal test:* all $m$ regions colored. *Path cost:* irrelevant (1 per step; every solution costs $m$).

(Coloring regions in a fixed order is enough, since the order does not change which complete colorings exist; this is the formulation of a constraint satisfaction problem, Chapter 6.)

**b.** I discretize the room into the relevant locations: the monkey's start $L_0$, the crates' initial locations $L_1, L_2$, and the spot $L_B$ under the bananas. The monkey is 3 feet tall and each crate 3 feet high, so standing on one crate it reaches about 6 feet, and on two stacked crates about 9 feet, enough for the bananas at 8 feet.

- *States:* the monkey's location; the location of each crate; for each crate whether it is on the floor or on the other crate; whether the monkey is on the floor, on a crate, or on top of the stack; whether it has the bananas.
- *Initial state:* monkey at $L_0$ on the floor, crate 1 at $L_1$ and crate 2 at $L_2$ on the floor, no bananas.
- *Actions:* $Walk(l)$ (monkey on the floor); $Push(x, l)$ (monkey on the floor, at the same location as crate $x$, nothing on $x$): moves the monkey and crate $x$ to $l$; $Stack(x, y)$ (monkey on the floor, crates $x$ and $y$ at its location and on the floor, nothing on either): puts $x$ on $y$; $ClimbUp$ and $ClimbDown$ (onto or off the crate or the stack at its location); $Grasp$ (monkey at $L_B$ on top of a two-crate stack): gets the bananas.
- *Goal test:* the monkey has the bananas. *Path cost:* 1 per action.

A solution: $Walk(L_1)$, $Push(1, L_B)$, $Walk(L_2)$, $Push(2, L_B)$, $Stack(2, 1)$, $ClimbUp$, $ClimbUp$, $Grasp$.

**c.** Let the file have records $1, \dots, N$ and suppose exactly one of them is illegal. Since records are processed independently, running the program on any subset of the records tells whether the illegal record is in that subset.

- *States:* the interval $[lo, hi]$ of records that may still contain the illegal one.
- *Initial state:* $[1, N]$.
- *Actions:* $Test(lo, mid)$: run the program on records $lo, \dots, mid$, for some $lo \le mid < hi$.
- *Transition model:* the result depends on the observed outcome: $[lo, mid]$ if the message appears, $[mid+1, hi]$ otherwise. (So this is really a problem with sensing, whose solution is a conditional plan, as in Chapter 4.)
- *Goal test:* $lo = hi$. *Path cost:* 1 per test (or the number of records processed).

Choosing $mid$ in the middle gives binary search, which finds the record with $\lceil \log_2 N \rceil$ tests in the worst case, the best possible. (If several records may be illegal, the state must be a set of candidate records, and the goal is to find one of them.)

**d.**

- *States:* $(a, b, c)$ with $0 \le a \le 12$, $0 \le b \le 8$, $0 \le c \le 3$, the gallons in each jug ($13 \cdot 9 \cdot 4 = 468$ states).
- *Initial state:* $(0, 0, 0)$.
- *Actions:* $Fill(j)$ from the faucet, $Dump(j)$ onto the ground, $Pour(i, j)$ from jug $i$ to jug $j$, $i \ne j$.
- *Transition model:* $Fill(j)$ sets jug $j$ to its capacity; $Dump(j)$ sets it to 0; $Pour(i, j)$ moves $\min(x_i, C_j - x_j)$ gallons from $i$ to $j$, where $x$ is the content and $C$ the capacity.
- *Goal test:* some jug contains exactly 1 gallon. *Path cost:* 1 per action.

This is `PourProblem((0, 0, 0), goals={1}, capacities=(12, 8, 3))` in aima-python. An optimal solution has 3 actions: $Fill(12)$ gives $(12, 0, 0)$, $Pour(12, 8)$ gives $(4, 8, 0)$, $Pour(12, 3)$ gives $(1, 8, 3)$. No 2-action sequence works, since after one fill and one pour the possible contents are 4, 9, 5 or 0 gallons in the source jug.
