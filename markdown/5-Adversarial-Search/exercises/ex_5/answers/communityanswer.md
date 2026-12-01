**Design.** The environment runs a turn-taking game with $n$ players, each with a fixed total time allocation, as with a chess clock. The environment state is the game state *plus* the remaining time on each player's clock, and both are part of what each player perceives. On its turn a player receives the position and its remaining time and must return a move; the time it took is deducted from its clock. A player whose clock runs out loses (its flag falls), whatever the position. Outcomes are vectors of utilities, one per player, as in multiplayer games.

Two details matter in practice: the time must be measured by the environment, not reported by the agent, and the agent must be stopped if it exceeds its time, so each move is computed in a separate process that is killed at the deadline.

```python
import time
import multiprocessing as mp


class RealTimeGameEnvironment:
    """An n-player, turn-taking game in which every player has a fixed time
    allocation; the clocks are part of the environment state.
    game: an aima Game whose to_move(state) returns a player index 0..n-1;
    players: functions (game, state, time_left) -> move, defined at top level."""

    def __init__(self, game, players, time_allocation):
        self.game, self.players = game, players
        self.clock = [time_allocation] * len(players)

    def run(self):
        state = self.game.initial
        while not self.game.terminal_test(state):
            p = self.game.to_move(state)
            move, elapsed = self.timed_move(p, state)
            self.clock[p] -= elapsed
            if move is None or self.clock[p] <= 0:
                return self.flag_fell(p)
            state = self.game.result(state, move)
        return [self.game.utility(state, p) for p in range(len(self.players))]

    def timed_move(self, p, state):
        with mp.Pool(1) as pool:  # the worker is terminated on exit
            start = time.monotonic()
            job = pool.apply_async(self.players[p], (self.game, state, self.clock[p]))
            try:
                move = job.get(timeout=self.clock[p])
            except mp.TimeoutError:
                move = None
            return move, time.monotonic() - start

    def flag_fell(self, loser):
        n = len(self.players)
        return [-1 if p == loser else 1 / (n - 1) for p in range(n)]
```

**Players.** A player that knows its remaining time must manage it. A simple and effective scheme allocates to each move a slice of the remaining time, e.g. $t = T/m$, where $T$ is the time left and $m$ an estimate of the number of moves still to play (say $m = 30$), and uses an anytime search, such as iterative deepening alpha–beta, that returns the best move found when the slice expires:

```python
from aima.games import iterative_deepening_alpha_beta_search

def timed_alpha_beta_player(game, state, time_left, moves_left=30):
    return iterative_deepening_alpha_beta_search(state, game,
                                                 time_limit=0.9 * time_left / moves_left)
```

Note that the aima-python function checks the time only between iterations, and therefore the last iteration may overrun the slice (which should leave some margin on the clock). Better schemes spend more time on moves where the best move changes between iterations, and less when one move is clearly best.

**Variants.** In a *truly* real-time game the world does not wait for the players: the environment advances in ticks of fixed duration, every player may submit an action at any time (in its own process), and at each tick the environment applies the actions received, with a default no-op for the players that sent nothing. The same structure applies, with the clock replaced by the global time, which is again part of the environment state; the players must then reason about what the world will look like when their action takes effect.
