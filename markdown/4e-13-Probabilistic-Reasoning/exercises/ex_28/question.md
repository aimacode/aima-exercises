

PacLabs has just created a new type of mini power pellet that is small enough for Pacman to carry around with him when he's running around mazes. Unfortunately, these mini-pellets don't guarantee that Pacman will win all his fights with ghosts, and they look just like the regular dots Pacman carries around to snack on.<br>

Pacman just ate a snack ($P$), which was either a mini-pellet ($+p$), or a regular dot ($-p$), and is about to get into a fight ($W$), which he can win ($+w$) or lose ($-w$). Both these variables are unknown, but fortunately, Pacman is a master of probability. He knows that his bag of snacks has 5 mini-pellets and 15 regular dots. He also knows that if he ate a mini-pellet, he has a 70% chance of winning, but if he ate a regular dot, he only has a 20% chance.<br>

1.  What is $P(+w)$, the marginal probability that Pacman will win?<br>

2.  Pacman won! Hooray! What is the conditional probability $P(+p \,|\, +w)$ that the food he ate was a mini-pellet, given that he won?<br>

    Pacman can make better probability estimates if he takes more information into account. First, Pacman's breath, $B$, can be bad ($+b$) or fresh ($-b$). Second, there are two types of ghost ($M$): mean ($+m$) and nice ($-m$). Pacman has encoded his knowledge about the situation in the Bayes net in Figure 1.<br>

3.  What is the probability of the atomic event $(-m, +p, +w, -b)$, where Pacman eats a mini-pellet and has fresh breath before winning a fight against a nice ghost?<br>

4.  Which of the following conditional independence statements are guaranteed to be true by the Bayes net graph structure?<br>

    &emsp;(i) $W \perp\!\!\!\perp B$<br>

    &emsp;(ii) $W \perp\!\!\!\perp B \,|\, P$<br>

    &emsp;(iii) $M \perp\!\!\!\perp P$<br>

    &emsp;(iv) $M \perp\!\!\!\perp P \,|\, W$<br>

    &emsp;(v) $M \perp\!\!\!\perp B$<br>

    &emsp;(vi) $M \perp\!\!\!\perp B \,|\, P$<br>

    &emsp;(vii) $M \perp\!\!\!\perp B \,|\, W$<br>

    For the remainder of this question, use the half of the joint probability table that has been computed for you in Figure 2.<br>

5.  What is the marginal probability, $P(+m, +b)$ that Pacman encounters a mean ghost and has bad breath?<br>

6.  Pacman observes that he has bad breath and that the ghost he's facing is mean. What is the conditional probability, $P(+w \,|\, +m, +b)$, that he will win the fight, given his observations?<br>

7.  Pacman's utility is +10 for winning a fight, -5 for losing a fight, and -1 for running away from a fight. Pacman wants to maximize his expected utility. Given that he has bad breath and is facing a mean ghost, should he stay and fight, or run away? Justify your answer numerically!<br>

<figure id="pacl-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/fa09_midterm_pacman_tpp_bn.svg" alt="fa09_midterm_pacman_tpp_bn" style="width:80%">
  <figcaption><center><b>Figure 1: A Bayesian network for Exercise <a class="exerciseRef" title="" href="#">13.PACL</a>.</b></center></figcaption>
</figure>

<figure id="pacl-figure-table">
  <table style="border-collapse:collapse; margin:0.5em auto"> <tr><td colspan=5 style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid"><b>$\qquad P(M,P,W,B) \qquad$</b></td></tr> <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+p$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+w$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+b$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">0.0600</td></tr> <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+p$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+w$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-b$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">0.0150</td></tr> <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+p$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-w$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+b$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">0.0400</td></tr> <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+p$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-w$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-b$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">0.0100</td></tr> <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-p$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+w$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+b$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">0.0150</td></tr> <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-p$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+w$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-b$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">0.0225</td></tr> <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-p$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-w$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+b$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">0.1350</td></tr> <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$-p$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$-w$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$-b$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.2025</td></tr> </table>
  <figcaption><center><b>Figure 2: A table for Exercise <a class="exerciseRef" title="" href="#">13.PACL</a>.</b></center></figcaption>
</figure>
