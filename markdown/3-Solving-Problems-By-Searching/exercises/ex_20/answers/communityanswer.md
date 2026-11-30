A state is the sequence of the 9 squares read row by row, with 0 for the blank; an action is identified by the square the blank moves to. Both versions use recursive depth-limited search and never undo the move just made (a cheap way of avoiding the most common repeated states).

```python
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
MOVES = {}                       # blank square -> squares the blank can move to
for i in range(9):
    r, c = divmod(i, 3)
    MOVES[i] = [(r + dr) * 3 + c + dc for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))
                if 0 <= r + dr < 3 and 0 <= c + dc < 3]


# Version 1: each successor is a new copy of the parent state.
def successors_copy(state, blank):
    for j in MOVES[blank]:
        s = list(state)
        s[blank], s[j] = s[j], 0
        yield tuple(s), j

def dls_copy(state, blank, limit, prev, counter):
    counter[0] += 1
    if state == GOAL:
        return []
    if limit == 0:
        return None
    for child, j in successors_copy(state, blank):
        if j != prev:
            plan = dls_copy(child, j, limit - 1, blank, counter)
            if plan is not None:
                return [j] + plan
    return None


# Version 2: a single mutable state, modified in place and restored on backtracking.
def dls_inplace(state, blank, limit, prev, counter, goal=list(GOAL)):
    counter[0] += 1
    if state == goal:
        return []
    if limit == 0:
        return None
    for j in MOVES[blank]:
        if j != prev:
            state[blank], state[j] = state[j], 0        # make the move
            plan = dls_inplace(state, j, limit - 1, blank, counter)
            state[j], state[blank] = state[blank], 0    # undo it
            if plan is not None:
                return [j] + plan
    return None


def iterative_deepening(start, inplace):
    counter = [0]
    dls = dls_inplace if inplace else dls_copy
    state = list(start) if inplace else tuple(start)
    for limit in range(32):          # every 8-puzzle state is within 31 moves
        plan = dls(state, start.index(0), limit, None, counter)
        if plan is not None:
            return plan, counter[0]
    return None, counter[0]


if __name__ == '__main__':
    import time
    for start in [(1, 3, 6, 5, 2, 8, 4, 0, 7), (5, 1, 3, 4, 0, 2, 7, 8, 6),
                  (4, 1, 2, 0, 8, 7, 6, 3, 5)]:
        for inplace in (False, True):
            t = time.process_time()
            plan, nodes = iterative_deepening(start, inplace)
            print(inplace, len(plan), nodes, time.process_time() - t)
```

Both versions generate exactly the same nodes in the same order, so they find the same solutions; e.g., for the three start states above the solutions have 9, 12 and 17 moves, and both versions generate 1198, 7960 and 110102 nodes respectively. Only the cost per node differs.

- The copying version allocates a new 9-element state for every node generated, i.e., $O(n)$ time per node for an $n$-tile puzzle plus the work of the memory allocator and garbage collector; its memory use is $O(nd)$ for depth $d$, since one state is alive on each level of the recursion.
- The in-place version changes two entries to make a move and two to undo it, $O(1)$ time per node, and uses $O(n + d)$ memory: one state plus the recursion stack.

So the in-place version is faster by a constant factor per node, and the factor grows with the size of the state (it is larger for the 15- or 24-puzzle, or for domains with big states). How large it is depends on the language: in C, where copying 9 bytes is almost free, the difference is small; in Python, where building a tuple is an allocation, it is more noticeable, but much of the cost of each node is interpreter overhead common to both versions. The price of the in-place version is that it is easy to get wrong: every modification must be undone exactly, also when the recursion returns early, and the state cannot be stored (e.g., in an explored set) without copying it. For iterative deepening, which stores no states, it is the natural choice; this is how fast IDA* solvers for sliding-tile puzzles are written.
