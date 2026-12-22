This would work if there were no recursive rules in the knowledge base. But suppose the knowledge base contains the sentences:

$$\begin{array}{lll} Member(x,[x|r]) \\ Member(x,r) \Rightarrow Member(x,[y|r]) \end{array}$$

Now take the query $Member(3,[1,2,3])$, with a backward chaining system. We unify the query with the consequent of the implication to get the substitution $\theta = \{x/3, y/1, r/[2,3]\}$. We then substitute this in to the left-hand side to get $Member(3,[2,3])$ and try to back chain on that with the substitution $\theta$. When we then try to apply the implication again, we get a failure because $y$ cannot be both $1$ and $2$. In other words, the failure to standardize apart causes failure in some cases where recursive rules would result in a solution if we did standardize apart.
