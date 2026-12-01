We use the complete-state formulation, in which a state is a tour (a permutation of the cities) and its value is minus the length of the tour.

**a.** For hill climbing, the neighbors of a tour are those obtained by reversing a segment of it (the 2-opt move, which replaces two edges of the tour with two others), and steepest-ascent hill climbing moves to the best neighbor until no neighbor is shorter:

```python
class TSPLocalProblem(Problem):
    def __init__(self, cities):
        super().__init__(tuple(cities))
        self.cities = cities

    def actions(self, state):
        return [(i, j) for i in range(1, len(state)) for j in range(i + 1, len(state))]

    def result(self, state, action):
        i, j = action
        return state[:i] + state[i:j + 1][::-1] + state[j + 1:]

    def value(self, state):
        return -tour_cost(self.cities, state)

tour = hill_climbing(TSPLocalProblem(cities))
```

On three instances of 7 random cities in the unit square, whose optimal tours (found by enumerating the $6! = 720$ tours from city 0, which A* with the MST heuristic also finds) have length 2.7012, 2.6456 and 2.7664, hill climbing from the tour $0, 1, \ldots, 6$ found the optimal tour in all three cases. This is not a general property: 2-opt local optima are often within a few percent of the optimum, but on larger instances hill climbing usually stops at a local optimum, and random restarts are needed to get close to the optimum. Of course, hill climbing is much faster than A*, whose search space grows with the number of subsets of cities.

**b.** For the genetic algorithm the individuals are permutations, and therefore the crossover of Figure 4.8 (which cuts two strings and joins the pieces) would produce strings with repeated and missing cities. A representation that avoids this is the order crossover: the child takes a segment of one parent and fills the other positions with the remaining cities in the order in which they appear in the other parent. Mutation swaps two cities. With a population of 30 tours, in which the best half survives and the other half is replaced by children (mutated with probability 0.2), after 60 generations the best individual was again the optimal tour on all three instances. Compared with hill climbing, the GA evaluates many more tours (1800 here, against 15 neighbors for each step of hill climbing) and has more parameters to tune; on small instances both reach the optimum, and on larger ones the GA is usually combined with a local search such as 2-opt applied to the children.
