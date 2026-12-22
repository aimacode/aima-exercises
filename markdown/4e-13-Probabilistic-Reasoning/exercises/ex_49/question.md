

A $k$-<i>zigzag</i> network has $k$ Boolean root variables and $k+1$ Boolean leaf variables, where root $i$ is connected to leaves $i$ and $i+1$. Figure 1 shows an example for $k= 3$, where each $D_i$ represents a Boolean disease variable and each $S_j$ is a Boolean symptom variable.<br>

1.  Does having symptom $S_4$ affect the probability of disease $D_1$? Why or why not?<br>

2.  Using only conditional probabilities from the model, express the probability of having symptom $S_1$ but not symptom $S_2$, given disease $D_1$.<br>

3.  Can exact inference in a $k$-zigzag net can be done in time $O(k)$? Explain.<br>

4.  Suppose the values of all the symptom variables have been observed, and you would like to do Gibbs sampling on the disease variables (i.e., sample each variable given its Markov blanket). What is the largest number of non-evidence variables that have to be considered when sampling any particular disease variable? Explain your answer.<br>

5.  Suppose $k= 50$. You would like to run Gibbs sampling for 1 million samples. Is it a good idea to precompute all the sampling distributions, so that when generating each individual sample no arithmetic operations are needed? Explain.<br>

6.  A $k$-zigzag++ network is a $k$-zigzag network with two extra variables: one is a root connected to all the leaves and one is a leaf to which all the roots are connected. You would like to run Gibbs sampling for 1 million samples in a 50-zigzag++ network. Is it a good idea to precompute all the sampling distributions? Explain.<br>

7.  Returning to the $k$-zigzag network, let us assume that in every case the values of all symptom and disease variables are observed. This means that we can consider training a neural net to predict diseases from symptoms directly (rather than using a Bayes net and probabilistic inference), where the symptoms are inputs to the neural net and the diseases are the outputs. The issue is the internal connectivity of the neural net: to which diseases should the symptoms be connected? A neural-net expert opines that we can simply reverse the arrows in the figure, so that $D_1$ is predicted only as a function $f_1(S_1,S_2)$ and so on (The functions $f_i$ will be learned from data, but the representation of $f_i$ and the learning algorithm is not relevant here.) The reasoning is that argues that because $D_1$ doesn't affect $S_3$ and $S_4$, they are not needed for predicting $D_1$. Is the expert right? Explain.<br>

<figure id="zgzg-figure">
  <div style="text-align:center"><img src="https://aimacode.github.io/aima-exercises/figures/fa14_final_bayesnet.svg" alt="fa14_final_bayesnet" style="width:288px">
  </div>
  <figcaption><center><b>Figure 1: A 3-zigzag Bayes net.</b></center></figcaption>
</figure>
