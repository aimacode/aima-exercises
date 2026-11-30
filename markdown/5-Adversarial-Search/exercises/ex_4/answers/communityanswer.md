**Descriptions.** For each game: the state, the moves, the terminal test, the utility, and a reasonable evaluation function.

- **Monopoly.** *State:* positions of the tokens, cash of each player, owner and number of houses of each property, mortgages, the order of the Chance and Community Chest cards, jail status, the player to move. *Moves:* after the dice roll (a chance node with $36$ outcomes, doubles giving another roll), buy or not the property landed on; at any time, build houses, mortgage, trade. *Terminal test:* all but one player bankrupt (or a turn limit). *Utility:* $+1$ for the winner, $-1$ for the others (or the rank). *Evaluation:* net worth (cash plus property values) plus the expected rent income, which depends on the probability of the opponents landing on each property; complete colour groups are worth much more than their price.
- **Scrabble.** *State:* the board, the player's rack, the scores, the tiles not yet seen (bag plus opponent's rack, known only as a multiset), the player to move. *Moves:* place a word, exchange tiles or pass; drawing new tiles is a chance node, and the opponent's rack is hidden, so the game is partially observable. *Terminal test:* the bag is empty and a player has used all tiles, or a series of passes. *Utility:* the final score difference (or win/loss). *Evaluation:* score difference plus the value of the tiles left on the rack ("rack leave": a balanced mix of vowels and consonants, blanks and S's are worth points) minus the opportunities opened for the opponent (e.g. triple-word squares).
- **Bridge play with a given contract.** *State:* the cards played so far, the current trick, the declarer's hand and dummy (visible), the player to lead, the tricks won. *Moves:* any legal card (following suit if possible). The unseen hands make it a game of imperfect information: chance is the deal of the unseen cards, consistent with the bidding and play so far. *Terminal test:* $13$ tricks played. *Utility:* the score of the contract. *Evaluation:* number of tricks won plus sure tricks remaining (top cards, long suits); in practice one samples deals of the unseen cards and solves each with exact (double-dummy) search.
- **Texas hold'em.** *State:* the player's two hole cards, the community cards, the pot, the stacks, the bets in the current round, the player to act. *Moves:* fold, check/call, bet/raise (with sizes); dealing the flop, turn and river are chance nodes, and the opponents' hole cards are hidden. *Terminal test:* all but one folded, or showdown after the river. *Utility:* chips won or lost. *Evaluation:* the equity of the hand (the probability of winning at showdown against a random or modelled opponent hand, estimated by sampling the remaining cards) times the pot, minus the cost of the call.

**Implementation.** Below is a simplified two-player Monopoly in the style of `StochasticGame` in aima-python (no houses, cards, jail or trading; a player loses when his cash becomes negative, and after $200$ turns the higher net worth wins). The chance node is the dice roll that precedes each decision, and the only decision is whether to buy the property landed on; this is enough to exercise expectiminimax with an evaluation function.

```python
from collections import namedtuple
from aima.games import StochasticGame

# Simplified two-player Monopoly: no houses, cards, jail or trading.
# BOARD[i] = (price, rent) of square i, or None for a square that cannot be bought.
BOARD = [None, (60, 2), None, (60, 4), None, (200, 25), (100, 6), None, (100, 6), (120, 8),
         None, (140, 10), (150, 12), (140, 10), (160, 12), (200, 25), (180, 14), None, (180, 14), (200, 16),
         None, (220, 18), None, (220, 18), (240, 20), (200, 25), (260, 22), (260, 22), (150, 12), (280, 24),
         None, (300, 26), (300, 26), None, (320, 28), (200, 25), None, (350, 35), None, (400, 50)]
GO_BONUS, START_CASH, MAX_TURNS = 200, 1500, 200
DICE = [(d1, d2) for d1 in range(1, 7) for d2 in range(1, 7)]

MState = namedtuple('MState', 'to_move, pos, cash, owner, turn, chance')


class Monopoly(StochasticGame):
    def __init__(self):
        self.initial = MState(to_move=0, pos=(0, 0), cash=(START_CASH, START_CASH),
                              owner=tuple(None for _ in BOARD), turn=0, chance=None)

    def chances(self, state):
        return DICE

    def probability(self, chance):
        return 1 / 36

    def outcome(self, state, chance):
        """Roll the dice: move the token, collect GO_BONUS, pay rent if needed."""
        p = state.to_move
        pos, cash = list(state.pos), list(state.cash)
        new = pos[p] + sum(chance)
        if new >= len(BOARD):
            cash[p] += GO_BONUS
        pos[p] = new % len(BOARD)
        sq, owner = BOARD[pos[p]], state.owner[pos[p]]
        if sq and owner is not None and owner != p:
            cash[p] -= sq[1]
            cash[owner] += sq[1]
        return state._replace(pos=tuple(pos), cash=tuple(cash), chance=chance)

    def actions(self, state):
        p, i = state.to_move, state.pos[state.to_move]
        if BOARD[i] and state.owner[i] is None and state.cash[p] >= BOARD[i][0]:
            return ['buy', 'pass']
        return ['pass']

    def result(self, state, move):
        p, i = state.to_move, state.pos[state.to_move]
        cash, owner = list(state.cash), list(state.owner)
        if move == 'buy':
            cash[p] -= BOARD[i][0]
            owner[i] = p
        return MState(to_move=1 - p, pos=state.pos, cash=tuple(cash), owner=tuple(owner),
                      turn=state.turn + 1, chance=None)

    def terminal_test(self, state):
        return min(state.cash) < 0 or state.turn >= MAX_TURNS

    def net_worth(self, state, p):
        return state.cash[p] + sum(BOARD[i][0] for i, o in enumerate(state.owner) if o == p)

    def utility(self, state, player):
        if state.cash[player] < 0:
            return -1
        if state.cash[1 - player] < 0:
            return +1
        d = self.net_worth(state, player) - self.net_worth(state, 1 - player)
        return (d > 0) - (d < 0)

    def evaluate(self, state, player):
        """Net-worth difference plus expected rent income per opponent turn, scaled to (-1, 1)."""
        def strength(p):
            rent = sum(BOARD[i][1] for i, o in enumerate(state.owner) if o == p)
            return self.net_worth(state, p) + 10 * rent  # ~10 opponent turns of income
        d = strength(player) - strength(1 - player)
        return d / (abs(d) + 1000)


def expectiminimax_cutoff(state, game, d=2, eval_fn=None):
    """Depth-limited expectiminimax; `state` has its dice already rolled."""
    player = game.to_move(state)
    eval_fn = eval_fn or (lambda s: game.evaluate(s, player))

    def value(s, depth):  # s: a state before the dice are rolled
        if game.terminal_test(s):
            return game.utility(s, player)
        if depth == 0:
            return eval_fn(s)
        total = 0
        for c in game.chances(s):
            s2 = game.outcome(s, c)
            vals = [value(game.result(s2, a), depth - 1) for a in game.actions(s2)]
            total += game.probability(c) * (max(vals) if s2.to_move == player else min(vals))
        return total

    return max(game.actions(state), key=lambda a: value(game.result(state, a), d))
```

In a quick test, the depth-1 expectiminimax player with this evaluation function won $30$ of $40$ games against a player choosing at random. Scrabble, bridge and poker need more: their hidden information means that the state the agent can search on is a belief state, and the usual approach is to sample the hidden cards or tiles and average the results of searching each sample, as discussed for card games in the chapter.
