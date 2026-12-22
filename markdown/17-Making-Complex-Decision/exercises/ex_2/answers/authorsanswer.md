The best way to calculate this is NOT by thinking of all ways to get to any given square and how likely all those ways are, but to compute the occupancy probabilities at each time step. These are as follows:

|       |   | $\mathit{Right}$ | $\mathit{Right}$ | $\mathit{Right}$ | $\mathit{Up}$ | $\mathit{Up}$ |
|:-----:|--:|----:|----:|-----:|------:|-------:|
| (1,1) | 1 | .1  | .02 | .011 | .0075 | .00854 |
| (1,2) |   | .1  | .09 | .075 | .0238 | .01076 |
| (1,3) |   |     | .01 | .010 | .0698 | .08260 |
| (2,1) |   | .8  | .24 | .064 | .0779 | .06883 |
| (2,3) |   |     |     | .008 | .0074 | .01810 |
| (3,1) |   |     | .64 | .256 | .0576 | .01547 |
| (3,2) |   |     |     | .064 | .2112 | .06720 |
| (3,3) |   |     |     |      | .0520 | .21130 |
| (4,1) |   |     |     | .512 | .0768 | .01344 |
| (4,2) |   |     |     |      | .4160 | .49856 |
| (4,3) |   |     |     |      |       | .00520 |

Projection in an HMM involves multiplying the vector of occupancy probabilities by the transition matrix. Here, the only difference is that there is a different transition matrix for each action.
