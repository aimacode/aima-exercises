This is an experiment to do, and the drawing depends on the carpet; what follows is the kind of path that one usually obtains and its interpretation.

The path is mostly a boustrophedon: parallel strips, back and forth, with each stroke going forward and backward over the same strip before moving sideways by a little less than the width of the nozzle, so that consecutive strips overlap. At the end there are a few extra strokes over spots that were still visibly dirty, and some detours around the edges and the corners of the carpet.

In terms of the chapter:

- the overall plan is hierarchical: "vacuum the carpet" is refined into "vacuum strip $i$" for $i = 1, \ldots, n$, and each strip into strokes, which are refined only when they are executed (the exact position of each stroke is chosen on the spot);
- since the dirt cannot be fully observed (fine dust is not visible), covering every point of the carpet is a sensorless, i.e., conformant, plan: the overlap of the strips makes it work whatever the position of the invisible dirt;
- the extra strokes on visible dirt are execution monitoring and replanning. The cleaner checks the result of each stroke and repeats it when the precondition of moving on ("this part is clean") is not satisfied, which also makes the plan conditional on what is seen;
- the detours around obstacles and edges are local repairs of the plan, done when an action (a straight stroke) cannot be executed as planned.
