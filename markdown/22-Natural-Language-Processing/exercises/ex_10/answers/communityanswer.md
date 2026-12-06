Let $rel(i) \in \{0,1\}$ say whether the $i$-th answer is relevant, $R$ the number of relevant documents in the collection, and, where averages are meant, average each measure over a set of test queries.

**a.** Precision at 20: $P@20 = \frac{1}{20}\sum_{i=1}^{20} rel(i)$ (equivalently the number of relevant documents in the top 20). If relevance is graded, use the sum of the grades in the top 20.

**b.** The rank $r$ of the first relevant document, which measures the effort spent; to average over queries, use the reciprocal rank $1/r$ (0 if there is no relevant document), whose average is the *mean reciprocal rank*. If effort is what matters, one can also average $r-1$, the number of useless documents examined ("expected search length").

**c.** Recall of the whole retrieved list: $\frac{\#\text{relevant retrieved}}{R}$. Precision is secondary here because the searcher reads everything anyway, although for a given recall a shorter list costs her less, so recall together with the length of the list (or precision) is the full picture.

**d.** Success at 100: $S@100 = 1$ if at least one of the first 100 documents is relevant and $0$ otherwise; averaged over queries, it is the probability that the hour of work finds what is needed. The rank within the top 100 is irrelevant, since the hour is paid in full anyway.

**e.** The net value of the whole list of $n$ answers, of which $k$ relevant:

$$V = B\,k - A\,n - C\,(R - k)\ ,$$

which, as a function of the list, rewards recall (through $B$ and $C$) and penalizes long lists of irrelevant answers (through $A$). Its expectation over queries is the measure; note that the order of the list does not matter because she reads everything.

**f.** A measure that models the stopping rule: for example, suppose she continues to rank $i$ only if the precision so far, $P@i$, is at least a threshold $\tau$ (say $\frac{1}{2}$), after a few initial documents. Let $m$ be the first rank at which $P@m < \tau$ (or the end of the list); the measure is the number of relevant documents she collects, $\sum_{i=1}^{m} rel(i)$. A smoother version, which assumes she continues after each document with probability $p$, is rank-biased precision, $(1-p)\sum_i rel(i)\,p^{\,i-1}$; either way, relevant documents near the top are worth much more than those further down, since early bad results make her stop.
