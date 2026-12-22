

In California, whether it rains or not from each day to the next forms a Markov chain (note: this is a terrible model for real weather). However, sometimes California is in a drought and sometimes it is not. Whether California is in a drought from each day to the next itself forms a Markov chain, and the state of this Markov chain affects the transition probabilities in the rain-or-shine Markov chain. The state diagram for droughts, rain given drought, and rain given no drought appear in Figure 1.<br>

1.  Draw a dynamic Bayes net which encodes this behavior. Use variables $D_{t-1}$, $D_t$, $D_{t+1}$, $R_{t-1}$, $R_t$, and $R_{t+1}$. Assume that on a given day, it is determined whether or not there is a drought before it is determined whether or not it rains that day.<br>

2.  Draw the CPT for $D_t$ in the above DBN. Fill in the actual numerical probabilities.<br>

3.  Draw the CPT for $R_t$ in the above DBN. Fill in the actual numerical probabilities.<br>

    Suppose we are observing the weather on a day-to-day basis, but we cannot directly observe whether California is in a drought or not. We want to predict whether or not it will rain on day $t+1$ given observations of whether or not it rained on days 1 through $t$.<br>

4.  First, we need to determine whether California will be in a drought on day $t+1$. Derive a formula for $P(D_{t+1}|r_{1:t})$ in terms of the given probabilities (the transition probabilities on the above state diagrams) and $P(D_t|r_{1:t})$ (that is, you can assume we've already computed the probability there is a drought today given the weather over time).<br>

5.  Now derive a formula for $P(R_{t+1}|r_{1:t})$ in terms of $P(D_{t+1}|r_{1:t})$ and the given probabilities.<br>

<figure id="drgt-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/drgt-figure.svg" alt="drgt-figure" style="max-width:100%">
  <figcaption><center><b>Figure 1: State diagrams for drought, (+d) rain given drought, and (-d) rain given no drought.</b></center></figcaption>
</figure>
