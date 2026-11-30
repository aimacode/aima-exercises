Nothing definite can be concluded in either case.

- The optimistic reachable set is a superset of the set of states actually reachable by some refinement of the plan. If it contains the goal set, then in particular it intersects it, which only says that the plan is not ruled out: some refinement *might* reach the goal, but the true reachable set could still miss it entirely. (Containing the whole goal set is no stronger than intersecting it, because the description is still an overestimate.)
- The pessimistic reachable set is a subset of the states actually reachable. If it does not meet the goal set, the plan is not guaranteed to work, but the states reachable and not included in the pessimistic set may still contain goal states, so the plan may succeed.

The two cases in which one can conclude something are the opposite ones: if the optimistic set does not intersect the goal, the plan certainly fails; if the pessimistic set intersects the goal, some refinement certainly achieves it.
