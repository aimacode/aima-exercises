**a.** Initial state: as described in the question.

Goal test: you have banana.

Successor function: open any box you have the key for, get the contents of any open box.

Cost function: number of actions.

**b.** Initial state: ABABAECCEC.

Goal test: is the state E

Successor function: apply an equality substituting one subsequence for the other.

Cost function: number of transformations.

**c.** Initial state: all floor squares unpainted, you start standing on one unpainted floor square.

Goal test: all floor squares painted.

Successor function: paint current tile, move to adjacent unpainted floor tile.

Cost function: number of moves.

**d.** Initial state: all containers stacked on the ship.

Goal test: all containers unloaded.

Successor function: move crane to a certain location, pick up a container, put down container.

Cost function: time taken to unload ship.
