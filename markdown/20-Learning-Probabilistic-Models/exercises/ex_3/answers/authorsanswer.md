This is a nontrivial sequential decision problem, but can be solved using the tools developed in the book. It leads into general issues of statistical decision theory, stopping rules, etc. Here, we sketch the "straightforward" solution.

We can think of this problem as a simplified form of POMDP (see Chapter 17). The "belief states" are defined by the numbers of cherry and lime candies observed so far in the sampling process. Let these be $C$ and $L$, and let $U(C,L)$ be the utility of the corresponding belief state. In any given state, there are two possible decisions: $sell$ and $sample$. There is a simple Bellman equation relating $Q$ and $U$ for the sampling case:

$$Q(C,L,sample) = P(cherry|C,L)U(C+1,L) + P(lime|C,L)U(C,L+1)$$

Let the posterior probability of each $h_i$ be $P(h_i|C,L)$, the size of the bag be $N$, and the fraction of cherries in a bag of type $i$ be $f_i$. Then the value obtained by selling is given by the value of the sampled candies (which Ann gets to keep) plus the price paid by Bob (which equals the expected utility of the remaining candies for Bob):

$$Q(C,L,sell) = Cc_A + L\ell_A + \sum_i P(h_i|C,L)[(f_i N - C)c_B + ((1-f_i)N - L)\ell_B]$$

and of course we have

$$U(C,L) = \max\{Q(C,L,sell),Q(C,L,sample)\}\ .$$

Thus we can set up a dynamic program to compute $Q$ given the obvious boundary conditions for the case where $C+L= N$. The solution of this dynamic program gives the optimal policy for Ann. It will have the property that if she should sell at $(C,L)$, then she should also sell at $(C,L+k)$ for all positive $k$. Thus, the problem is to determine, for each $C$, the threshold value of $L$ at or above which she should sell. A minor complication is that the formula for $P(h_i|C,L)$ should take into account the non-replacement of candies and the finiteness of $N$, otherwise odd things will happen when $C+L$ is close to $N$.
