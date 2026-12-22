

In this question, we consider the efficiency of variable elimination as a function of the elimination ordering. For any variable, $X$, let $|X|$ denote the size of $X$'s range (the number of values it can take). At any stage in the variable elimination process, there will be a set of factors $\mathcal{F} = \{F_1, \ldots F_n \}$. Each factor $F_i$ can be written as $P(L_i \,|\, R_i)$, where $L_i$ and $R_i$ are both sets of variables (for simplicity, assume that there is no evidence). For any variable $X$, we define $I(X)$ to be the set of indices of factors that include $X$: $I(X) = \{i~|~X \in (L_i \cup R_i)\}$.<br>

When eliminating a specific variable, $Y$, we start by joining the appropriate factors from $\mathcal{F}$ to create a single joined factor, called $\mathit{join}(Y, \mathcal{F})$. Note that $\mathit{join}(Y, \mathcal{F})$ is created <i>before</i> performing the elimination step, so it still includes $Y$.<br>

1.  For a given factor, $F$, we use $\mathit{size}(F)$ to denote the size of the table needed to represent $F$. Give a precise general expression for $\mathit{size}(\mathit{join}(Y, \mathcal{F}))$, using the notation above.<br>

2.  Consider a generic Bayes net with variables $X \in V$ that encodes a set of initial factors $\mathcal{F}_0$, where the query is to compute the marginal $\mathbf{P}(Q)$. Formulate a standard search problem (as in Chapter <a class="chapterRef" title="" href="#">search-chapter</a>) that determines the optimal variable elimination ordering, where cost is measured by the sum of the sizes of the tables created during elimination. Note that for this problem we are only concerned with the sum of the sizes of the tables created by the <i>join</i> step, not the smaller tables that are subsequently created by the <i>eliminate</i> step. (You may also find it helpful to use the notation $\mathit{eliminate}(X, F)$ to denote the result of summing over values of a variable $X$ to eliminate $X$ from factor $F$.)<br>

3.  Let $W$ be the set of variables remaining to be eliminated and let $parents(X)$ and $children(X)$ denote the sets containing all of X's parents/children in the Bayes net. Which of the following are admissible heuristics for the search problem you defined in part (b)?<br>

    &emsp;(i) $|W|$<br>

    &emsp;(ii) $|\mathcal{F}|$<br>

    &emsp;(iii) $\sum_{\text{X} \in W} |\text{X}|$<br>

    &emsp;(iv) $\prod_{\text{X} \in W} |\text{X}|$<br>

    &emsp;(v) $\sum_{\text{X} \in W} \left(|\text{X}| \prod_{\text{Y} \in \text{parents(X)}} |\text{Y}| \right)$<br>

    &emsp;(vi) $\sum_{\text{X} \in W} \left(|\text{X}| \prod_{\text{Y} \in \text{children(X)}} |\text{Y}| \right)$<br>

4.  Consider the query $P(D \,|\, +e, +c)$ on the Bayes net given in Figure 1. Draw the complete search tree for finding the optimal elimination order for this problem. Annotate nodes with states, and annotate costs and actions on the edges. Hint: the start state is $( \{ P(A), P(B\,|\, A), P(+c\,|\, B), P(D\,|\, B), P(+e\,|\, +c, D) \}, \{ A, B \} )$, and your tree should have five nodes in all. What is the optimal plan and what is its cost?<br>

<figure id="elmo-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/sp12_final_search-ve-bayes-net.svg" alt="sp12_final_search-ve-bayes-net" style="width:20%">
  <figcaption><center><b>Figure 1: A Bayesian network for Exercise <a class="exerciseRef" title="" href="#">13.ELMO</a>.</b></center></figcaption>
</figure>
