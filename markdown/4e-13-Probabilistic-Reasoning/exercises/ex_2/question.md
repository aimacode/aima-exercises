

Recall that any directed acyclic graph $G$ has an associated family of probability distributions, which consists of all probability distributions that can be represented by a Bayes net with structure $G$. Consider the the six directed acyclic graphs in Figure 1.<br>

1.  Assume all we know about the joint distribution $P(A,B,C)$ is that it can be represented by the product $P(A\,|\, B,C) P(B\,|\, C) P(C)$. Which of the six graphs are guaranteed to be able to represent $P(A, B, C)$?<br>

2.  Now assume all we know about the joint distribution $P(A,B,C)$ is that it can be represented by the product $P(C\,|\, B) P(B\,|\, A) P(A)$. Which of the six graphs are guaranteed to be able to represent $P(A, B, C)$?<br>

<figure id="dags-figure">
  <div style="text-align:center"> <img src="https://aimacode.github.io/aima-exercises/figures/fa12_midterm2_bayes_nets.svg" alt="fa12_midterm2_bayes_nets" style="height:288px; max-width:100%">
  </div>
  <figcaption><center><b>Figure 1: Six directed acyclic graphics.</b></center></figcaption>
</figure>
