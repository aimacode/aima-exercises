

There has been an outbreak of mumps in your college. You feel fine, but you're worried that you might already be infected. You decide to use Bayes nets to analyze the probability that you've contracted the mumps.<br>

You first think about the following two factors:<br>

<ul>
  <li>
    You think you have immunity from the mumps ($+i$) due to being vaccinated recently, but the vaccine is not completely effective, so you might not be immune ($-i$).
  </li>
  <li>
    Your roommate didn't feel well yesterday, and though you aren't sure yet, you suspect they might have the mumps ($+r$).
  </li>
</ul>

Denote these random variables by $I$ and $R$. Let the random variable $M$ take the value $+m$ if you have the mumps, and $-m$ if you do not. You write down the Bayes net in Figure 1 to describe your chances of being sick:<br>

1.  Compute the joint distribution $P(I,R,M)$ over $I$, $R$, and $M$, giving all eight of its entries.<br>

2.  What is the marginal probability $P(+m)$ that you have the mumps?<br>

3.  Assuming you do have the mumps, you're concerned that your roommate may have the disease as well. What is the probability $P(+r\,|\, +m)$ that your roommate has the mumps given that you have the mumps? Note that you still don't know whether or not you have immunity.<br>

4.  You're still not sure if you have enough information about your chances of having the mumps, so you decide to include two new variables in the Bayes net. Your roommate went to a party over the weekend, and there's some chance another person at the party had the mumps ($+f$). Furthermore, both you and your roommate were vaccinated at a clinic that reported a vaccine mix-up. Whether or not you got the right vaccine ($+v$ or $-v$) has ramifications for both your immunity ($I$) and the probability that your roommate has since contracted the disease ($R$). Accounting for these, you draw the modified Bayes net shown in Figure 2. Which of the following statements are <i>guaranteed</i> to be true for this Bayes net?<br>

    &emsp;(i) $V \perp\!\!\!\perp M\,|\, I,\ R$<br>

    &emsp;(ii) $V \perp\!\!\!\perp M\,|\, R$<br>

    &emsp;(iii) $M \perp\!\!\!\perp F\,|\, R$<br>

    &emsp;(iv) $V \perp\!\!\!\perp F$<br>

    &emsp;(v) $V \perp\!\!\!\perp F\,|\, M$<br>

    &emsp;(vi) $V \perp\!\!\!\perp F\,|\, I$<br>

<figure id="mump-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/fa11_midterm_basic_net-crop.svg" alt="fa11_midterm_basic_net-crop" style="width:70%">
  <figcaption><center><b>Figure 1: A Bayes net for the mumps, with the variables $I$ (immunity), $R$ (roommate has the mumps), and $M$ (you have the mumps), and its conditional probability tables.</b></center></figcaption>
</figure>

<figure id="mump-figure-2">
  <img src="https://aimacode.github.io/aima-exercises/figures/fa11_midterm_big_net-crop.svg" alt="fa11_midterm_big_net-crop" style="width:40%">
  <figcaption><center><b>Figure 2: The Bayes net of Figure 1 extended with the variables $V$ (right vaccine) and $F$ (someone at the party had the mumps).</b></center></figcaption>
</figure>
