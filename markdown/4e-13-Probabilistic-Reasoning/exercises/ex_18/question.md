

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

1.  Fill in the following table with the joint distribution over $I$, $M$, and $R$, $P(I,M,R)$.<br>

    <table style="border-collapse:collapse; margin:0.5em auto">
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid"><b>$I$</b></td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid"><b>$R$</b></td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid"><b>$M$</b></td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid"><b>$\qquad P(I,R,M) \qquad$</b></td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$+i$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$+i$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid"></td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$+i$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$+i$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid"></td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$-i$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.056</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$-i$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.024</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$-i$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$-r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$+m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.024</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$-i$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$-r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$-m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.096</td></tr>
    </table>

2.  What is the marginal probability $P(+m)$ that you have the mumps?<br>

3.  Assuming you do have the mumps, you're concerned that your roommate may have the disease as well. What is the probability $P(+r\,|\, +m)$ that your roommate has the mumps given that you have the mumps? Note that you still don't know whether or not you have immunity.<br>

    enumerate<br>

    You're still not sure if you have enough information about your chances of having the mumps, so you decide to include two new variables in the Bayes net. Your roommate went to a party over the weekend, and there's some chance another person at the party had the mumps ($+f$). Furthermore, both you and your roommate were vaccinated at a clinic that reported a vaccine mix-up. Whether or not you got the right vaccine ($+v$ or $-v$) has ramifications for both your immunity ($I$) and the probability that your roommate has since contracted the disease ($R$). Accounting for these, you draw the modified Bayes net shown in Figure 2:<br>

    enumerate<br>

4.  Which of the following statements are <i>guaranteed</i> to be true for this Bayes net?<br>

    1.  $V \perp\!\!\!\perp M\,|\, I,\ R$<br>

    2.  $V \perp\!\!\!\perp M\,|\, R$<br>

    3.  $M \perp\!\!\!\perp F\,|\, R$<br>

    4.  $V \perp\!\!\!\perp F$<br>

    5.  $V \perp\!\!\!\perp F\,|\, M$<br>

    6.  $V \perp\!\!\!\perp F\,|\, I$<br>

<figure id="mump-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/fa11_midterm_basic_net-crop.svg" alt="fa11_midterm_basic_net-crop" style="width:70%">
  <figcaption><center><b>Figure 1: Figure for Exercise <a class="exerciseRef" title="" href="#">13.MUMP</a>.</b></center></figcaption>
</figure>

<figure id="mump-figure-2">
  <img src="https://aimacode.github.io/aima-exercises/figures/fa11_midterm_big_net-crop.svg" alt="fa11_midterm_big_net-crop" style="width:40%">
  <figcaption><center><b>Figure 2: Figure for Exercise <a class="exerciseRef" title="" href="#">13.MUMP</a>.</b></center></figcaption>
</figure>
