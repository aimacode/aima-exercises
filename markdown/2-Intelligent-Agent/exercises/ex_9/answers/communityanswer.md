Both agents keep a model of the world, like the model-based reflex agent; they differ in how the action is chosen. In the goal-based agent a search (or planning) procedure finds a sequence of actions whose predicted outcome satisfies the goal; the agent executes it, and replans when the world does not behave as predicted. In the utility-based agent each action is evaluated by the expected utility of its outcomes.

```python
def goal_based_agent_program(model, goal_test, actions, result, update_state, search):
    state, plan, last_action = None, [], None

    def program(percept):
        nonlocal state, plan, last_action
        state = update_state(state, last_action, percept, model)
        if goal_test(state):
            last_action = 'NoOp'
            return last_action
        if not plan or not plan_still_valid(plan, state):
            # search in the model for a sequence of actions reaching the goal,
            # e.g. with breadth-first or A* search over (actions, result, goal_test)
            plan = search(state, actions, result, goal_test)
            if plan is None:
                last_action = 'NoOp'
                return last_action
        last_action = plan.pop(0)
        return last_action

    def plan_still_valid(plan, state):
        s = state
        for a in plan:
            if a not in actions(s):
                return False
            s = result(s, a)
        return goal_test(s)

    return program


def utility_based_agent_program(model, actions, outcomes, utility, update_state):
    """outcomes(state, action) returns a list of (probability, next_state) pairs."""
    state, last_action = None, None

    def program(percept):
        nonlocal state, last_action
        state = update_state(state, last_action, percept, model)

        def expected_utility(action):
            return sum(p * utility(s1) for p, s1 in outcomes(state, action))

        last_action = max(actions(state), key=expected_utility)
        return last_action

    return program
```

The utility-based program above looks one step ahead; for sequential problems, `utility` should be the utility of the state taking into account the best future behavior (as computed in Chapter 17), or the agent can look several steps ahead with an expectimax search over `outcomes`.
