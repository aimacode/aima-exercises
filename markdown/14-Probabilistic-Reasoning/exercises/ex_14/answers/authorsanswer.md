**a.** Although (i) in some sense depicts the "flow of information" during calculation, it is clearly incorrect as a network, since it says that given the measurements $M_1$ and $M_2$, the number of stars is independent of the focus. (ii) correctly represents the causal structure: each measurement is influenced by the actual number of stars and the focus, and the two telescopes are independent of each other. (iii) shows a correct but more complicated network&mdash;the one obtained by ordering the nodes $M_1$, $M_2$, $N$, $F_1$, $F_2$. If you order $M_2$ before $M_1$ you would get the same network except with the arrow from $M_1$ to $M_2$ reversed.

**b.** (ii) requires fewer parameters and is therefore better than (iii).

**c.** To compute $\mathbf{P}(M_1|N)$, we will need to condition on $F_1$ (that is, consider both possible cases for $F_1$, weighted by their probabilities).

$$\begin{aligned} \mathbf{P}(M_1|N) &= \mathbf{P}(M_1|N,F_1)\mathbf{P}(F_1|N) + \mathbf{P}(M_1|N,\lnot F_1)\mathbf{P}(\lnot F_1|N) \\ &= \mathbf{P}(M_1|N,F_1)\mathbf{P}(F_1) + \mathbf{P}(M_1|N,\lnot F_1)\mathbf{P}(\lnot F_1) \end{aligned}$$

Let $f$ be the probability that the telescope is out of focus. The exercise states that this will cause an "undercount of three or more stars," but if $N$ = 3 or less the count will be 0 if the telescope is out of focus. If it is in focus, then we will assume there is a probability of $e$ of counting one too few, and $e$ of counting one too many. The rest of the time $(1-2e)$, the count will be accurate. Then the table is as follows:

<div style="text-align:center">
<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid"></td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$N= 1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$N= 2$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$N= 3$</td></tr>
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid">$M_1 = 0$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">f + e(1-f)</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">f</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">f</td></tr>
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid">$M_1 = 1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">(1-2e)(1-f)</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">e(1-f)</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">0.0</td></tr>
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid">$M_1 = 2$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">e(1-f)</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">(1-2e)(1-f)</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">e(1-f)</td></tr>
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid">$M_1 = 3$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">0.0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">e(1-f)</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">(1-2e)(1-f)</td></tr>
  <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-bottom:1px solid">$M_1 = 4$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">0.0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">0.0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">e(1-f)</td></tr>
</table>
</div>

Notice that each column has to add up to 1. Reasonable values for $e$ and $f$ might be 0.05 and 0.002.

**d.** This question causes a surprising amount of difficulty, so it is important to make sure students understand the reasoning behind an answer. One approach uses the fact that it is easy to reason in the forward direction, that is, try each possible number of stars $N$ and see whether measurements $M_1= 1$ and $M_2 = 3$ are possible. (This is a sort of mental simulation of the physical process.) An alternative approach is to enumerate the possible focus states and deduce the value of $N$ for each. Either way, the solutions are $N=2$, 4, or $\geq 6$.

**e.** We cannot calculate the most likely number of stars without knowing the prior distribution $P(N)$. Let the priors be $p_2$, $p_4$, and $p_{ {\geq}6}$. The posterior for $N= 2$ is $p_2 e^2 (1-f)^2$; for $N= 4$ it is at most $p_4ef$ (at most, because with $N= 4$ the out-of-focus telescope could measure 0 instead of 1); for $N\geq 6$ it is at most $p_{ {\geq}6} f^2$. If we assume that the priors are roughly comparable, then $N= 2$ is most likely because we are told that $f$ is much smaller than $e$.

For follow-up or alternate questions, it is easy to come up with endless variations on the same theme involving sensors, failure nodes, hidden state. One can also add in complex mechanisms, as for the $Starts$ variable in Exercise 13.DCAR.
