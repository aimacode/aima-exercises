The simulator below builds on `Agent` and `Environment` from aima-python (`agents.py`). Every part of the world is a parameter: the geography (a list of squares and a function giving the square reached by a move), the dirt placement (a function choosing the dirty squares), the sensor (a function computing the percept), the set of actuators the agent may use, and the cost of each action. The performance measure is the one of the book: one point for each clean square at each time step, minus the optional action costs.

```python
import random
from aima.agents import Agent, Environment


class VacuumWorld(Environment):

    def __init__(self, squares, neighbors, dirt, sensor, actuators, action_cost=None):
        super().__init__()
        self.squares = list(squares)          # geography
        self.neighbors = neighbors            # neighbors(loc, action) -> new loc or None
        self.dirty = set(dirt(self.squares))  # dirt placement
        self.sensor = sensor                  # sensor(env, agent) -> percept
        self.actuators = actuators            # actions the agent can execute
        self.action_cost = action_cost or (lambda action: 0)

    def percept(self, agent):
        return self.sensor(self, agent)

    def execute_action(self, agent, action):
        if action not in self.actuators:
            action = 'NoOp'
        if action == 'Suck':
            self.dirty.discard(agent.location)
        elif action != 'NoOp':
            agent.location = self.neighbors(agent.location, action) or agent.location
        agent.performance -= self.action_cost(action)

    def step(self):
        super().step()
        for agent in self.agents:             # one point per clean square per step
            agent.performance += len(self.squares) - len(self.dirty)

    def default_location(self, thing):
        return random.choice(self.squares)


def two_squares():
    """The world of Figure 2.2."""
    step = {('A', 'Right'): 'B', ('B', 'Left'): 'A'}
    return dict(squares=['A', 'B'],
                neighbors=lambda loc, a: step.get((loc, a)),
                dirt=lambda sq: [s for s in sq if random.random() < 0.5],
                sensor=lambda env, ag: (ag.location,
                                        'Dirty' if ag.location in env.dirty else 'Clean'),
                actuators={'Left', 'Right', 'Suck', 'NoOp'})


def reflex_vacuum_program(percept):
    location, status = percept
    if status == 'Dirty':
        return 'Suck'
    return 'Right' if location == 'A' else 'Left'


def average_score(make_world, program, runs=100, steps=1000):
    total = 0
    for _ in range(runs):
        env = VacuumWorld(**make_world())
        agent = Agent(program)
        env.add_thing(agent)
        env.run(steps)
        total += agent.performance
    return total / runs


print(average_score(two_squares, reflex_vacuum_program))
```

With the reflex agent of Figure 2.8 the average score over 1000 steps is about $1999$ out of a maximum of $2000$ (the expected value is $1999.25$): the only points lost are those of the one or two steps needed to clean the initial dirt.

To change the world one only writes a new configuration function: e.g., an $n \times m$ grid with obstacles is a list of $(x, y)$ squares and a `neighbors` function that returns `None` for moves into walls; a sensor that also reports bumps, or the dirt status of all squares, is a different `sensor`; a world where moves cost a point uses `action_cost=lambda a: a in ('Left', 'Right')`. Dirt that reappears can be added by overriding `exogenous_change`.
