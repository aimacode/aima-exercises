

Abhishek has been getting a lot of spam recently and is not satisfied with his email client's Naive Bayes spam classifier. Thankfully, he knows about Bayes Nets and has decided to implement his own spam classifier. It is your job to help him model his Bayes Nets and train them. The following are 4 Bayes Nets he is considering. Each variable can take on the values {0, 1}.<br>

<div style="text-align:center">
<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center"><img src="https://aimacode.github.io/aima-exercises/figures/20-SPBN-1.svg" alt="20-SPBN-1" style="max-width:100%"></td><td style="padding:2px 8px; text-align:center"><img src="https://aimacode.github.io/aima-exercises/figures/20-SPBN-2.svg" alt="20-SPBN-2" style="max-width:100%"></td><td style="padding:2px 8px; text-align:center"><img src="https://aimacode.github.io/aima-exercises/figures/20-SPBN-3.svg" alt="20-SPBN-3" style="max-width:100%"></td><td style="padding:2px 8px; text-align:center"><img src="https://aimacode.github.io/aima-exercises/figures/20-SPBN-4.svg" alt="20-SPBN-4" style="max-width:100%"></td></tr>
  <tr><td style="padding:2px 8px; text-align:center">(a)</td><td style="padding:2px 8px; text-align:center">(b)</td><td style="padding:2px 8px; text-align:center">(c)</td><td style="padding:2px 8px; text-align:center">(d)</td></tr>
</table>
</div>

1.  Abhishek wants to know how much memory he needs to store each of these Bayes Nets on disk. The amount of memory depends on the number of values he would need to store in the CPTs for that Bayes Net. For each of the nets above give the <b>least</b> number of parameters he would need to store to completely specify the Bayes Net.<br>

2.  It's now time to train the Bayes Nets. Abhishek has training datasets $D_{l},D_{m}, D_s$ and a test dataset $D_t$. The number of training examples in each set vary as $|D_{l}| \gt |D_{m}| \gt |D_s|$. $e_{tr}$ and $e_{te}$ represent train and test errors and their arguments represent which dataset a model was trained on. For example, $e_{tr}(A,D_l)$ refers to the training error of model A on dataset $D_l$.<br>

    &emsp;(i) Abhishek tries a bunch of experiments using model $D$. In a typical scenario (where train and test data are sampled from the same underlying distribution), order the following errors by their expected value.<br>

        &emsp;&emsp;A. Order $e_{tr}(D, D_l), e_{tr}(D, D_m), e_{tr}(D,D_s)$<br>

        &emsp;&emsp;B. Order $e_{te}(D, D_l), e_{te}(D, D_m), e_{te}(D, D_s)$<br>

        &emsp;&emsp;C. Order $e_{tr}(D, D_l), e_{te}(D, D_l)$<br>

        &emsp;&emsp;D. Order $e_{tr}(D, D_s), e_{te}(D, D_s)$<br>

    &emsp;(ii) Abhishek is now trying to compare performance across different models. Order the following errors by their expected value:<br>

        &emsp;&emsp;A. $e_{tr}(A,D_l), e_{tr}(B,D_l), e_{tr}(D,D_l)$<br>

        &emsp;&emsp;B. $e_{te}(A,D_l), e_{te}(B,D_l), e_{te}(D,D_l)$
