

This exercise considers the implementation of search algorithms in
Prolog. Suppose that <code>successor(X,Y)</code> is true when state
<code>Y</code> is a successor of state <code>X</code>; and that
<code>goal(X)</code> is true when <code>X</code> is a goal state. Write
a definition for <code>solve(X,P)</code>, which means that
<code>P</code> is a path (list of states) beginning with <code>X</code>,
ending in a goal state, and consisting of a sequence of legal steps as
defined by <code>successor</code>. You will find that depth-first search
is the easiest way to do this. How easy would it be to add heuristic
search control?
