Note: this is the only exercise to cover the material in Section 19.5. Although the basic ideas of computational learning theory are both important and elegant, it is not easy to find good exercises that are suitable for an AI class as opposed to a theory class. If you are teaching a graduate class, or an undergraduate class with a strong emphasis on learning, it might be a good idea to use some of the exercises from Kearns and Vazirani (1994).

1.  If each test is an arbitrary conjunction of literals, then a decision list can represent an arbitrary DNF (disjunctive normal form) formula directly. The DNF expression $C_1 \lor C_2 \lor \cdots \lor C_n$, where $C_i$ is a conjunction of literals, can be represented by a decision list in which $C_i$ is the $i$th test and returns $True$ if successful. That is:

    $$\begin{array}{lll} C_1 \rightarrow True; \\ C_2 \rightarrow True; \\ \ldots \\ C_n \rightarrow True; \\ True \rightarrow False \end{array}$$

    Since any Boolean function can be written as a DNF formula, then any Boolean function can be represented by a decision list.

2.  A decision tree of depth $k$ can be translated into a decision list whose tests have at most $k$ literals simply by encoding each path as a test. The test returns the corresponding leaf value if it succeeds. Since the decision tree has depth $k$, no path contains more than $k$ literals.
