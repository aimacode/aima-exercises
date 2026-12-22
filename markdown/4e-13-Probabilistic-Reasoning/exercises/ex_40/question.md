

The idea behind weighted model counting (WMC) is to use the machinery of SAT-solvers to perform probabilistic inference. As noted in Equation (<a class="equationRef" title="" href="#">enumeration-equation</a>), the answer to a probabilistic query $\mathbf{P}(X\,|\, \mathbf{e})= \alpha \mathbf{P}(X,\mathbf{e})$ is obtained by normalizing a sum of joint probabilities of the form $P(x,\mathbf{e}, \mathbf{y})$ where $\mathbf{y}$ denotes values of the hidden variables. Because $X$, $\mathbf{E}$, and $\mathbf{Y}$ together constitute all the variables in the Bayes net, the probabilities $P(x,\mathbf{e}, \mathbf{y})$ for the possible worlds $x,\mathbf{e},\mathbf{y}$ are just products of conditional probabilities from the network.<br>

A WMC algorithm is a particular kind of SAT-solver that, given a CNF sentence $S$ with weights $W(l)$ associated with each literal $l$, computes the sum of the weights of all satisfying assignments of $S$, where the weight of an assignment is the product of the weights of its constituent literals.<br>

1.  Suppose $S= [(A\lor B)\land (\lnot B \lor \lnot C)\land (\lnot B \lor C)]$, $W(A)= W(B)= W(C)= 0.7$, and $W(\lnot A)= W(\lnot B)= W(\lnot C)= 0.3$. Show that a WMC solver, given $S$ and $W$ as inputs, returns 0.21.<br>

2.  In order to use the WMC algorithm for inference, you will need to develop a translation from a Bayes net model to a weighted CNF representation. For the purposes of this exercise, you may assume that all variables in the Bayes net are Boolean, so they can be mapped directly into propositional variables in the CNF sentence. In addition, for every variable $V$ with parents $\mathbf{U}$, introduce a Boolean variable $R_{v|\mathbf{u}}$ for each possible value $v$ of $V$ and every combination of values $\mathbf{u}$ for $\mathbf{U}$. Now, given a query variable $X$ and evidence $\mathbf{e}$, show how to define a CNF sentence $S$ and weights $W(l)$ such that the WMC solver, given $S$ and $W$, returns a number equal to $P(X= true,\mathbf{e})$. Prove that your definition yields the correct answer.<br>

3.  Implementation project:<br>

    &emsp;(i) Identify a suitable Bayes net input format from one of the standard Bayes net packages, and find an efficient WMC solver.<br>

    &emsp;(ii) Implement the translation algorithm to convert any given Boolean-variable Bayes net, evidence set, and query into weighted CNF.<br>

    &emsp;(iii) Compare the computation time and memory requirements of exact inference in the Bayes net package versus running the WMC solver, for a range of networks, evidence sets, and queries. Comment on your results.
