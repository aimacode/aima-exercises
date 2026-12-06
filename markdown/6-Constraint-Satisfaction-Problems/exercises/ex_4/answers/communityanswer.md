**a. Rectilinear floor-planning.** The large rectangle has width $W$ and height $H$; the small rectangles $R_1, \ldots, R_m$ have sizes $w_i \times h_i$ and are placed with their sides parallel to those of the large one (on an integer grid, so that the domains are finite).
- *Variables:* the positions $(x_i, y_i)$ of the lower-left corner of each $R_i$ (and, if rotations by $90^\circ$ are allowed, a Boolean $o_i$ that swaps $w_i$ and $h_i$).
- *Domains:* $x_i \in \{0, \ldots, W - w_i\}$, $y_i \in \{0, \ldots, H - h_i\}$, which already keeps each rectangle inside the large one.
- *Constraints:* for every pair $i \ne j$, the rectangles do not overlap, i.e., one is to the left, to the right, below or above the other:

$$x_i + w_i \le x_j \ \vee\ x_j + w_j \le x_i \ \vee\ y_i + h_i \le y_j \ \vee\ y_j + h_j \le y_i.$$

Further requirements (some rooms adjacent, minimum distances, a room against the outer wall) are added as further constraints on the same variables.

**b. Class scheduling.** Given professors $P$, classrooms $R$, time slots $T$, classes $C$, and for each professor the set of classes he or she can teach:
- *Variables:* for each class $c$, three variables $\textit{Prof}_c$, $\textit{Room}_c$, $\textit{Time}_c$ (or a single variable whose values are triples).
- *Domains:* $\textit{Prof}_c \in \{p : p \text{ can teach } c\}$, $\textit{Room}_c \in R$, $\textit{Time}_c \in T$.
- *Constraints:* for every pair of classes $c \ne c'$:
  - $\textit{Time}_c = \textit{Time}_{c'} \Rightarrow \textit{Room}_c \ne \textit{Room}_{c'}$ (one class per room at a time);
  - $\textit{Time}_c = \textit{Time}_{c'} \Rightarrow \textit{Prof}_c \ne \textit{Prof}_{c'}$ (a professor teaches one class at a time).

  Optional extra constraints: room capacities ($\textit{Room}_c$ large enough for the class), classes of the same year in different slots, a maximum load per professor (a global counting constraint), and so on.

**c. Hamiltonian tour.** Given $N$ cities and the set $E$ of pairs of cities connected by a road:
- *Variables:* $X_1, \ldots, X_N$, where $X_i$ is the city visited in the $i$-th position.
- *Domains:* the set of cities; to break the symmetry of the starting point, fix $X_1$ to some city.
- *Constraints:* $\textit{Alldiff}(X_1, \ldots, X_N)$ (each city exactly once), and $(X_i, X_{i+1}) \in E$ for $i = 1, \ldots, N-1$ (consecutive cities are connected); for a closed tour also $(X_N, X_1) \in E$.

An equivalent formulation uses a successor variable $S_c$ for each city $c$, with domain the neighbors of $c$, the constraint $\textit{Alldiff}(S_1, \ldots, S_N)$, and a global constraint that the successor graph forms a single cycle (no subtours).
