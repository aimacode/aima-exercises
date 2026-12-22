**a.** Any path, no matter how bad it appears, might lead to an arbitrarily large reward (negative cost). Therefore, one would need to exhaust all possible paths to be sure of finding the best one.

**b.** Suppose the greatest possible reward is $c$. Then if we also know the maximum depth of the state space (e.g. when the state space is a tree), then any path with $d$ levels remaining can be improved by at most $cd$, so any paths worse than $cd$ less than the best path can be pruned. For state spaces with loops, this guarantee doesn't help, because it is possible to go around a loop any number of times, picking up $c$ reward each time.

**c.** The agent should plan to go around this loop forever (unless it can find another loop with even better reward).

**d.** The value of a scenic loop is lessened each time one revisits it; a novel scenic sight is a great reward, but seeing the same one for the tenth time in an hour is tedious, not rewarding. To accommodate this, we would have to expand the state space to include a memory&mdash;a state is now represented not just by the current location, but by a current location and a bag of already-visited locations. The reward for visiting a new location is now a (diminishing) function of the number of times it has been seen before.

**e.** Real domains with looping behavior include eating junk food and going to class.
