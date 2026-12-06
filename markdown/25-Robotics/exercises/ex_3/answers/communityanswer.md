Block A is centered at $(x, 0)$ and block B at $(0, y)$, both squares of side 2 with sides parallel to the axes. Two such squares overlap iff their centers are less than 2 apart in both coordinates, i.e., iff

$$|x - 0| < 2 \quad\text{and}\quad |0 - y| < 2\ .$$

The rods do not interfere, and each block can move along the whole of its rod, so the configuration space is the square $-10 \le x \le 10$, $-10 \le y \le 10$ (or $[-9, 9]^2$ if the blocks are not allowed to stick out past the ends of the rods; the shape is the same). The excluded zone is the open square $-2 < x < 2$, $-2 < y < 2$ in the middle; all other configurations are permitted (on its boundary the blocks touch without overlapping).

```
  y
    +-----------------------------------------+
 10 |                                         |
    |                                         |
    |                                         |
  7 |                   S                     |
    |                                         |
    |                                         |
    |                                         |
    |                                         |
  2 |                +-------+                |
    |                |XXXXXXX|                |
  0 |                |XXXXXXX|                |
    |                |XXXXXXX|                |
 -2 |                +-------+                |
    |                                         |
    |                                         |
    |                                         |
    |                                         |
 -7 |                   G                     |
    |                                         |
    |                                         |
-10 |                                         |
    +-----------------------------------------+
   -10              -2   0   2               10  x
```

In the drawing X marks the excluded zone, S the starting and G the ending configuration of the figure. The free space is a square with a square hole, so it is connected but not simply connected. The start and goal configurations of the figure, $\langle -0.5, 7\rangle$ and $\langle -0.5, -7\rangle$, lie on opposite sides of the hole and cannot be joined by the straight vertical path (B would pass through A); a path must go around the obstacle, e.g., $\langle -0.5, 7\rangle \to \langle -2, 7\rangle \to \langle -2, -7\rangle \to \langle -0.5, -7\rangle$, i.e., first slide A at least to $x = -2$, then move B down past it, then return A.
