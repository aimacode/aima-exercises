

Your company is working on a new model to sort people into a predicted class, $\hat{y} = \langle 0, 1\rangle$. In the table shown, you can see the results of the model over a population of 20 samples of the true classes, $y = \langle 0, 1\rangle$, for people across two groups, $a$ and $b$. Notice the mislabelled points in each entry.<br>

<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center; border-right:1px solid"></td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$\hat{y} = 0$</td><td style="padding:2px 8px; text-align:center">$\hat{y} = 1$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">Group $a$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$[0, 0, 0, 0, 0, 0, 1]$</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$[1, 1, 0]$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-right:1px solid">Group $b$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$[0, 0, 0, 0, 1]$</td><td style="padding:2px 8px; text-align:center">$[1, 1, 1, 1, 0]$</td></tr>
</table>

1.  Is the model <b>well calibrated</b>? If not, how might that be achieved with these data?<br>

2.  Does the model achieve <b>equal outcome</b>? If not, how might that be achieved with these data?<br>

3.  Does the model achieve <b>equal opportunity</b>? If not, how might that be achieved with these data?<br>

4.  Does the model have <b>equal impact</b>? If not, how might that be achieved with these data?<br>

5.  What constitutes a sensitive group? What if the groups, $\langle a, b\rangle$, were a person's race, such as, in the United States, black and white? What if the groups were a person's height, tall and short?<br>

6.  What constitutes a sensitive classification? What if this model was used to decide whether to give a longer sentence given predicted recidivism? What about if the model was used to decide whether to display an ad for shoes given predicted efficacy of the ad?<br>

7.  What other concerns, besides those mentioned, might arise in such attempts at classification?<br>

8.  What recommendations might you make to this company with regard to algorithmic fairness? Choose one recommendation and expand to describe how it might be implemented.
