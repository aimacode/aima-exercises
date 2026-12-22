

Your friend claims that he can write an effective Naive Bayes spam detector with only three features: the hour of the day that the email was received ($H\in \{1, 2, \dots, 24\}$), whether it contains the words "free money" ($W\in\{\textrm{yes},\textrm{no}\}$), and whether the email address of the sender is Known in his address book, Seen before in his inbox, or Unseen before ($E\in\{\textrm{K}, \textrm{S}, \textrm{U}\})$.<br>

1.  Flesh out the following information about this Bayes net:<br>

    &emsp;(i) Graph structure.<br>

    &emsp;(ii) Parameters.<br>

    &emsp;(iii) Size of the set of parameters.<br>

    Suppose now that you labeled three of the emails in your mailbox to test this idea:<br>

    <div style="text-align:center">
    <table style="border-collapse:collapse; margin:0.5em auto">
      <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid">spam or ham?</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">$H$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">$W$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">$E$</td></tr>
      <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid">spam</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">3</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">yes</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">S</td></tr>
      <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid">ham</td><td style="padding:2px 8px; text-align:left; border-right:1px solid">14</td><td style="padding:2px 8px; text-align:left; border-right:1px solid">no</td><td style="padding:2px 8px; text-align:left; border-right:1px solid">K</td></tr>
      <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-bottom:1px solid">ham</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-bottom:1px solid">15</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-bottom:1px solid">no</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-bottom:1px solid">K</td></tr>
    </table>
    </div>

2.  Use the three instances to estimate the maximum likelihood estimate of the parameters.<br>

3.  Using the maximum likelihood parameters, find the predicted class of a new datapoint with $H = 3$, $W = \mathrm{no}$, $E = U$.<br>

4.  You observe that you tend to receive spam emails in batches. In particular, if you receive one spam message, the next message is more likely to be a spam message as well. Describe a new graphical model that most naturally captures this phenomenon.<br>

    &emsp;(i) Graph structure.<br>

    &emsp;(ii) Parameters.<br>

    &emsp;(iii) Size of the set of parameters.
