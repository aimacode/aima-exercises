**a.** Initial state: all squares colored blue.

Goal test: each sub-square colored the same, and adjacent subsquares colored different.

Successor function: color a square red or blue.

Cost function: number of times squares are colored.

There are $2^{81}$ states.

**b.** To avoid recoloring squares we could either record squares that have been colored, and not allow them to be colored again, or color all the squares in a fixed order. We describe the latter:

Initial state: all squares colored blue, the top-left square is next to be colored.

Goal test: each sub-square colored the same, and adjacent subsquares colored different.

Successor function: if we haven't colored all squares yet, color the current square red or blue (this automatically updates the next square to be colored).

Cost function: number of squares colored.

There are $82 \cdot 2^{81}$ states, since we need to record whether there are squares left to be colored, and if so which square is next.

**c.** Initial state: all sub-squares colored blue, the top-left sub-square is next to be colored.

Goal test: adjacent sub-squares colored differently.

Successor function: if we haven't colored all sub-squares yet, color the current sub-square red or blue.

Cost function: number of sub-squares colored.

The state space has $10 \cdot 2^9$ nodes.

**d.** This problem has 2 solutions: as soon as you choose the color of any square, the color of any other square is determined.

**e.** Given a solution for problem (c) first determine final coloring of squares, after all actions are taken. Then color each of the squares the required color in order.

Given a solution for problem (b) first determine final coloring of squares. We know that each sub-square will be colored a single color, so we can color them in order to reach the same goal state.
