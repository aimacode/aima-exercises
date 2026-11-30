**a. False.** Perfect rationality means maximizing the expected performance given the percepts so far, not knowing everything. The reflex vacuum agent in the two-square world perceives only its own square, yet it is rational under the book's assumptions (Exercise 2.2a).

**b. True.** A pure reflex agent chooses its action from the current percept only, so it fails whenever the right action depends on the history. Example: the two-square vacuum world where each move costs one point. The percept $[A, Clean]$ requires $Right$ if $B$ has not been checked and $NoOp$ after $B$ has been cleaned; no reflex agent can do both.

**c. True.** In an environment where every action gives the same performance, e.g., an environment with a single possible action, or one whose performance measure is constant, every agent is rational.

**d. False.** The agent function maps the entire percept sequence to an action; the agent program receives only the current percept (it must keep any history itself, as internal state).

**e. False.** Some agent functions are not computable. For instance, an agent function that, given a percept encoding a Turing machine and its input, must answer $Halts$ or $Loops$ correctly cannot be implemented by any program. Also, on a fixed machine with finite memory, a function that depends on arbitrarily long percept histories cannot be implemented.

**f. True.** Take any environment in which all actions are equally good, e.g., the performance measure ignores the actions, or the agent has a single action. Then choosing at random achieves the maximum expected performance.

**g. True.** For example, the reflex vacuum agent is rational both in the two-square world where squares start dirty with probability $0.5$ and in the one where they start dirty with probability $0.9$ (its behavior is optimal for every initial configuration, so the prior does not matter).

**h. False.** Even without percepts, actions have different expected outcomes. In an unobservable two-square vacuum world, the sequence $Suck, Right, Suck$ guarantees a clean world, while an agent that always does $NoOp$ never cleans anything; the latter is not rational.

**i. False.** Poker involves chance and hidden cards. A rational player maximizes expected winnings, but can still lose a hand (and even a session) when the cards go against it.
