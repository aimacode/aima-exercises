

The Naïve Bayes model has been famously used for classifying spam. We will use it in the "bag-of-words" model:<br>

<ul>
  <li>
    Each email has binary label $Y$ which takes values in $\{\text{spam}, \text{ham}\}$.
  </li>
  <li>
    Each word $w$ of an email, no matter where in the email it occurs, is assumed to have probability $P(W = w \mid Y)$, where $W$ takes on words in a pre-determined dictionary. Punctuation is ignored.
  </li>
  <li>
    Take an email with $K$ words $w_1, \dots, w_K$. For instance: email "<code>hi hi you</code>" has $w_1 = \text{hi}, w_2 = \text{hi}, w_3 = \text{you}$. Its label is given by:<br>

    $\underset{y}{\arg\max}\ P(Y = y \mid w_1, \dots, w_K) = \underset{y}{\arg\max}\ P(Y = y) \prod_{i=1}^K P(W = w_i \mid Y = y)$.
  </li>
</ul>

1.  You are in possession of a bag of words spam classifier trained on a large corpus of emails. Below is a table of some estimated word probabilities.<br>

    <div style="display:inline-block; vertical-align:top; width:100%">
    <table style="border-collapse:collapse; margin:0.5em auto">
      <tr><td style="padding:2px 8px; text-align:center; border-right:1px solid">$W$</td><td style="padding:2px 8px; text-align:center">note</td><td style="padding:2px 8px; text-align:center">to</td><td style="padding:2px 8px; text-align:center">self</td><td style="padding:2px 8px; text-align:center">become</td><td style="padding:2px 8px; text-align:center">perfect</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(W \mid Y = \text{spam})$</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$1/6$</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$1/8$</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$1/4$</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$1/4$</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$1/8$</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-right:1px solid">$P(W \mid Y = \text{ham})$</td><td style="padding:2px 8px; text-align:center">$1/8$</td><td style="padding:2px 8px; text-align:center">$1/3$</td><td style="padding:2px 8px; text-align:center">$1/4$</td><td style="padding:2px 8px; text-align:center">$1/12$</td><td style="padding:2px 8px; text-align:center">$1/12$</td></tr>
    </table>
    </div>

    You are given a new email to classify, with only two words:<br>

    <code>perfect note</code><br>

    For what threshold value, $c$, in the expression $P(Y = \text{spam}) \gt c$, will the bag of words model predict the label "spam" as the most likely label?<br>

2.  You are given only three emails as a training set:<br>

    &emsp;(Spam): <code>dear sir, I write to you in hope of recovering my gold watch.</code><br>

    &emsp;(Ham): <code>hey, lunch at 12?</code><br>

    &emsp;(Ham): <code>fine, watch it tomorrow night.</code><br>

    Given the training set, what are the probability estimates for:<br>

    &emsp;(i) $P(W = \text{sir} \mid Y = \text{spam)}$<br>

    &emsp;(ii) $P(W = \text{watch} \mid Y = \text{ham)}$<br>

    &emsp;(iii) $P(W = \text{gauntlet} \mid Y = \text{ham)}$<br>

    &emsp;(iv) $P(Y = \text{ham)}$<br>

3.  <b>Becoming less naïve</b><br>

    <div style="display:inline-block; vertical-align:top; width:55%">
    We are now going to improve the representational capacity of the model. Presence of word $w_i$ will be modeled not by $P(W = w_i \mid Y)$, where it is only dependent on the label, but by $P(W = w_i \mid Y,\, W_{i-1})$, where it is also dependent on the previous word. The corresponding model for an email of only four words is given on the right.
    </div>

    <div style="display:inline-block; vertical-align:top; width:45%">
    <img src="https://aimacode.github.io/aima-exercises/figures/20-BOWS-1.svg" alt="20-BOWS-1" style="max-width:100%">
    </div>

    &emsp;(i) With a vocabulary consisting of $V$ words, what is the <i>minimal</i> number of conditional <b>word</b> probabilities that need to be estimated for this model?<br>

    &emsp;(ii) Which of the following are expected effects of using the new model instead of the old one, if both are trained with a very large set of emails (equal number of spam and ham examples)?<br>

        &emsp;&emsp;A. The entropy of the posterior $P(Y | W)$ should on average be lower with the new model. (In other words, the model will tend to be more confident in its answers.)<br>

        &emsp;&emsp;B. The accuracy on the <b>training</b> data should be higher with the new model.<br>

        &emsp;&emsp;C. The accuracy on the <b>held-out</b> data should be higher with the new model.
