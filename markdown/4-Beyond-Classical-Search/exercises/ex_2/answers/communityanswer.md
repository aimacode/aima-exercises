Simulated annealing works on complete configurations and needs (i) a state, (ii) a set of small random moves, and (iii) an objective ("energy") that is zero exactly on the acceptable layouts.

**State.** A layout uses all the pieces. It is described by the order in which the pieces are chained along each branch of the track, the orientation of every piece (a curved piece can turn left or right, a fork can be entered from either side), which connectors are joined together, and, for every joint, a deviation angle $\theta \in [-10^\circ, +10^\circ]$ from the proper alignment. Given these data, the position and heading of every piece follow by laying the pieces down one after the other from a fixed starting piece.

**Moves (neighbors).** Pick at random one of: change one joint angle by a small random amount (clipped to $\pm 10^\circ$); swap two pieces of the sequence; flip the orientation of a curved piece; disconnect two joints and reconnect them differently (this is the move that changes the topology, e.g. where a fork branch rejoins).

**Energy.** A sum of nonnegative penalties:
- for every pair of connectors that should be joined, the gap between them (distance between the endpoints plus the difference between their headings, the latter beyond the allowed $10^\circ$ slack);
- the number of loose ends (connectors joined to nothing), with a large weight;
- the area (or number of pairs) of overlapping pieces, except where a bridge legitimately crosses another track.

A layout is a solution exactly when the energy is $0$ (in practice, below a small tolerance). Simulated annealing then proceeds as usual: pick a random move, accept it if it lowers the energy, and otherwise accept it with probability $e^{-\Delta E/T}$, lowering $T$ slowly.

The slack is what makes this formulation sensible: with exact fits the energy would be zero only on a set of isolated discrete configurations, whereas the continuous angles let small moves reduce the gaps gradually, which is the situation where annealing works well. The weights of the penalty terms are a tuning choice.
