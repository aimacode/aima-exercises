**a.** The standard expectiminimax model assumes a fully observable game in which chance enters through random events that both players see. Among the games of the exercise only Monopoly fits it (the dice are the chance nodes, and the order of the shuffled Chance and Community Chest cards may be treated as further chance events, since nobody knows it). It is a game with more than two players, so the values are vectors of utilities, one per player, and each player maximizes its own component, while negotiations and trades between players are outside the model. In Scrabble the opponent's rack and the bag are hidden, in bridge play the cards of the other hands are hidden (with no chance after the deal), and in poker the opponents' cards are hidden; for these games expectiminimax is not appropriate, or only as a rough approximation. Expectiminimax is the function `expect_minmax` of `games.py`, which handles chance nodes through the methods `chances`, `outcome` and `probability` of a `StochasticGame`. A game is plugged in by defining those methods (for Monopoly, the 11 sums of two dice with their probabilities) and, since none of these games can be searched to the end, an evaluation function at a cutoff depth, as in the following variant (written for two players; with more players `value` returns a vector of utilities):

```python
def expect_minmax_cutoff(state, game, d=2, eval_fn=None):
    """expect_minmax of games.py, with the search cut off after d moves."""
    player = game.to_move(state)
    eval_fn = eval_fn or (lambda state: game.utility(state, player))

    def value(state, depth):  # state after the dice, a player to move
        vals = [chance_node(state, a, depth) for a in game.actions(state)]
        return max(vals) if game.to_move(state) == player else min(vals)

    def chance_node(state, action, depth):
        res_state = game.result(state, action)
        if game.terminal_test(res_state):
            return game.utility(res_state, player)
        if depth == 1:
            return eval_fn(res_state)
        return sum(game.probability(chance) * value(game.outcome(res_state, chance), depth - 1)
                   for chance in game.chances(res_state))

    return max(game.actions(state), key=lambda a: chance_node(state, a, d), default=None)
```

**b.** The scheme of the Monte Carlo exercise (sample the unknown, solve the resulting game exactly, average) fits the games in which the hidden information is the result of chance and its value for the decisions is limited: Monopoly (sampling the dice) and, sampling the hidden cards or tiles instead of the dice, bridge play (as in the program GIB, which samples the deals consistent with the bidding and the play) and Scrabble (as in Maven, which samples the opponent's rack). It is not appropriate for poker, where the essence of the game is the hiding and revealing of information (bluffing, betting to gather information). A player that assumes it will know the cards never sees the point of these actions, which is the weakness of averaging over clairvoyance in its most extreme form.

**c.** When the players do not have the same knowledge, each player must reason about belief states, i.e., about the sets (or the probability distributions) of states consistent with what it has observed, and must also take into account that the actions of the other players depend on their own private information. In practice, the belief state of a player is updated by Bayes' rule after every observation, including the opponents' actions (a high bid in poker or a signal of the partner in bridge makes some hands more likely), and the hidden information can then be sampled from this distribution instead of the uniform one, as GIB does with the deals. Furthermore, when one's own actions reveal information, the strategy must be randomized, and the appropriate solution concept is the equilibrium of the game in extensive form (computed, e.g., by counterfactual regret minimization in poker), whose size, however, makes abstraction of the game necessary.
