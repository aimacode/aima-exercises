**a.** (c) matches the equation. The equation describes absolute independence of the three genes, which requires no links among them.

**b.** (a) and (b). The *assertions* are the *absent* links; the extra links in (b) may be unnecessary but they do not assert an actual dependence. (c) asserts independence of genes which contradicts the inheritance scenario.

**c.** (a) is best. (b) has spurious links among the $H$ variables, which are not directly causally connected in the scenario described. (In reality, handedness may also be passed down by example/training.)

**d.** Notice that the $l\rightarrow r$ and $r\rightarrow l$ mutations cancel when the parents have different genes, so we still get 0.5.

<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-top:1px solid">$G_{mother}$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$G_{father}$</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$P(G_{child}= l| \ldots)$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(G_{child}= r| \ldots)$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-top:1px solid">$l$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$l$</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$1-m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$m$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid">$l$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$r$</td><td style="padding:2px 8px; text-align:center">$0.5$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$0.5$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid">$r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$l$</td><td style="padding:2px 8px; text-align:center">$0.5$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$0.5$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-bottom:1px solid">$r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">$r$</td><td style="padding:2px 8px; text-align:center; border-bottom:1px solid">$m$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">$1-m$</td></tr>
</table>

**e.** This is a straightforward application of conditioning:

$$\begin{aligned} P(G_{child}= l) &= \sum_{g_m,g_f} P(G_{child}= l|g_m,g_f) P(g_m,g_f)\\ &= \sum_{g_m,g_f} P(G_{child}= l|g_m,g_f) P(g_m)P(g_f)\\ &= (1-m)q^2 + 0.5q(1-q) + 0.5(1-q)q + m(1-q)^2\\ &= q^2 - mq^2 + q - q^2 + m -2mq + mq^2\\ &= q + m -2mq \end{aligned}$$

**f.** Equilibrium means that $P(G_{child}= l)$ (the prior, with no parent information) must equal $P(G_{mother}= l)$ and $P(G_{father}= l)$, i.e.,

$$q + m -2mq = q,\mbox{ hence } q=0.5.$$

But few humans are left-handed ($x\approx 0.08$ in fact), so something is wrong with the symmetric model of inheritance and/or manifestation. The "high-school" explanation is that the "right-hand gene is dominant," i.e., preferentially inherited, but current studies suggest also that handedness is not the result of a single gene and may also involve cultural factors. An entire journal (*Laterality*) is devoted to this topic.
