

A tree-augmented Naive Bayes model (<span style="font-variant:small-caps">Tanb</span>) is identical to a Naive Bayes model, except the features are no longer assumed conditionally independent given the class $Y$. Specifically, if $(X_1, X_2, \ldots, X_n)$ are the observable features, a <span style="font-variant:small-caps">Tanb</span> allows $X_1, \ldots, X_n$ to be in a tree-structured Bayes net in addition to having $Y$ as a parent. An example is given in Figure 1:<br>

1.  Suppose we observe no variables as evidence in the <span style="font-variant:small-caps">Tanb</span> above. What is the classification rule for the <span style="font-variant:small-caps">Tanb</span>? Write the formula in terms of the conditional distributions in the <span style="font-variant:small-caps">Tanb</span>.<br>

2.  Assume we observe all the variables $X_1 = x_1, X_2 = x_2, \ldots, X_6 = x_6$ in the <span style="font-variant:small-caps">Tanb</span> above. Write the classification rule for the <span style="font-variant:small-caps">Tanb</span> in terms of the conditional distributions.<br>

3.  Specify an elimination order that is efficient for variable elimination applied to the query $\mathbf{P}(Y \mid X_5 = x_5)$ in the <span style="font-variant:small-caps">Tanb</span> above (the query variable $Y$ should not be included in your ordering). How many variables are in the biggest factor (there may be more than one; if so, list only one of the largest) induced by variable elimination with your ordering? Which variables are they?<br>

4.  Specify an elimination order that is efficient for the query $P(X_3 \mid X_5 = x_5)$ in the <span style="font-variant:small-caps">Tanb</span> above (including $X_3$ in your ordering). How many variables are in the biggest factor (there may be more than one; if so, list only one of the largest) induced by variable elimination with your ordering? Which variables are they?<br>

5.  Does it make sense to run Gibbs sampling to do inference in a <span style="font-variant:small-caps">Tanb</span>? In two or fewer sentences, justify your answer.<br>

<figure id="tanb-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/sp11_final_tanb.svg" alt="sp11_final_tanb" style="width:40%">
  <figcaption><center><b>Figure 1: A <span style="font-variant:small-caps">Tanb</span> network for Exercise <a class="exerciseRef" title="" href="#">13.TANB</a>.</b></center></figcaption>
</figure>
