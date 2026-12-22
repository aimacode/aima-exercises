The translation uses the model of the opponent $OM(s)$ to fill in the opponent's actions, leaving our actions to be determined by the search algorithm. Let $P(s)$ be the state predicted to occur after the opponent has made all their moves according to $OM$. Note that the opponent may take multiple moves in a row before we get a move, so we need to define this recursively. We have $P(s) = s$ if $\text{Player}(s)$ is us or $\text{Terminal-Test}(s)$ is true, otherwise $P(s) = P(\text{Result}(s,OM(s)))$.

The search problem is then given by:

1.  Initial state: $P(S_0)$ where $S_0$ is the initial game state. We apply $P$ as the opponent may play first.

2.  Actions: defined as in the game by $\text{Actions}(s)$.

3.  Successor function: $\text{Result}'(s,a) = P(\text{Result}(s,a))$

4.  Goal test: goals are terminal states

5.  Step cost: the cost of an action is zero unless the resulting state $s'$ is terminal, in which case its cost is $M - \text{Utility}(s')$ where $M = \max_s \text{Utility}(s)$. Notice that all costs are non-negative.

Notice that the state space of the search problem consists of game states where we are to play and terminal states. States where the opponent is to play have been compiled out. One might alternatively leave those states in but just have a single possible action.

Any of the search algorithms of Chapter 3 can be applied. For example, depth-first search can be used to solve this problem, if all games eventually end. This is equivalent to using the minimax algorithm on the original game if $OM(s)$ always returns the minimax move in $s$.
