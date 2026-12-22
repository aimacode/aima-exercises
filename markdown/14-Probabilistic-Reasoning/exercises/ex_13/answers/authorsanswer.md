This question exercises many aspects of the student's understanding of Bayesian networks and uncertainty.

**a.** A suitable network is shown in Figure 1. The key aspects are: the failure nodes are parents of the sensor nodes, and the temperature node is a parent of both the gauge and the gauge failure node. It is exactly this kind of correlation that makes it difficult for humans to understand what is happening in complex systems with unreliable sensors.

**b.** No matter which way the student draws the network, it should not be a polytree because of the fact that the temperature influences the gauge in two ways.

**c.** The CPT for $G$ is shown below. Students should pay careful attention to the semantics of $F_G$, which is true when the gauge is *faulty*, i.e., *not* working.

<div style="text-align:center">
<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid"></td><td colspan=2 style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$T= Normal$</td><td colspan=2 style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$T= High$</td></tr>
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid"></td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$F_G$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$\lnot F_G$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$F_G$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$\lnot F_G$</td></tr>
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid">$G= Normal$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$y$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$x$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$1-y$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$1-x$</td></tr>
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-bottom:1px solid">$G= High$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">$1-y$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">$1-x$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">$y$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">$x$</td></tr>
</table>
</div>

**d.** The CPT for $A$ is as follows:

<div style="text-align:center">
<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid"></td><td colspan=2 style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$G= Normal$</td><td colspan=2 style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$G= High$</td></tr>
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid"></td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$F_A$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$\lnot F_A$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$F_A$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$\lnot F_A$</td></tr>
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid">$A$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">1</td></tr>
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-bottom:1px solid">$\lnot A$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">0</td></tr>
</table>
</div>

**e.** This part actually asks the student to do something usually done by Bayesian network algorithms. The great thing is that doing the calculation without a software package makes it easy to see the nature of the calculations that the algorithms are systematizing. It illustrates the magnitude of the achievement involved in creating complete and correct algorithms.

Abbreviating $T= High$ and $G= High$ by $T$ and $G$, the probability of interest here is $P(T|A,\lnot F_G,\lnot F_A)$. Because the alarm's behavior is deterministic, we can reason that if the alarm is working and sounds, $G$ must be $High$. Because $F_A$ and $A$ are d-separated from $T$, we need only calculate $P(T|\lnot F_G,G)$.

There are several ways to go about doing this. The "opportunistic" way is to notice that the CPT entries give us $P(G|T,\lnot F_G)$, which suggests using the generalized Bayes' Rule to switch $G$ and $T$ with $\lnot F_G$ as background:

$$P(T|\lnot F_G,G) \propto P(G|T,\lnot F_G) P(T|\lnot F_G)$$

We then use Bayes' Rule again on the last term:

$$P(T|\lnot F_G,G) \propto P(G|T,\lnot F_G) P(\lnot F_G|T) P(T)$$

A similar relationship holds for $\lnot T$:

$$P(\lnot T|\lnot F_G,G) \propto P(G|\lnot T,\lnot F_G) P(\lnot F_G|\lnot T) P(\lnot T)$$

Normalizing, we obtain

$$\begin{array}{lll} P(T|\lnot F_G,G) = \\ \qquad \frac{P(G|T,\lnot F_G) P(\lnot F_G|T) P(T)}{P(G|T,\lnot F_G) P(\lnot F_G|T) P(T) + P(G|\lnot T,\lnot F_G) P(\lnot F_G|\lnot T) P(\lnot T)} \end{array}$$

The "systematic" way to do it is to revert to joint entries (noticing that the subgraph of $T$, $G$, and $F_G$ is completely connected so no loss of efficiency is entailed). We have

$$P(T|\lnot F_G,G) = \frac{P(T,\lnot F_G,G)}{P(G,\lnot F_G)} = \frac{P(T,\lnot F_G,G)}{P(T,G,\lnot F_G) + P(\lnot T,G,\lnot F_G)}$$

Now we use the chain rule to rewrite the joint entries as CPT entries:

$$\begin{array}{lll} P(T|\lnot F_G,G) = \\ \qquad \frac{P(T)P(\lnot F_G|T)P(G|T,\lnot F_G)}{P(T)P(\lnot F_G|T)P(G|T,\lnot F_G) + P(\lnot T)P(\lnot F_G|\lnot T)P(G|\lnot T,\lnot F_G)} \end{array}$$

which of course is the same as the expression arrived at above. Letting $P(T) = p$, $P(F_G|T) = g$, and $P(F_G | \lnot T) = h$, we get

$$P(T|\lnot F_G,G) = \frac{p(1-g)x}{p(1-g)x + (1-p)(1-h)(1-x)}$$

<figure id="nuclear-alarm-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/nuclear-alarm1.svg" alt="nuclear-alarm1" style="max-width:100%">
  <figcaption><center><b>Figure 1: A Bayesian network for the nuclear alarm problem.</b></center></figcaption>
</figure>
