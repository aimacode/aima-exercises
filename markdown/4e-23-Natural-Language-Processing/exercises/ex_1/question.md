

Consider a text corpus consisting of $N$ tokens of $d$ distinct words and the number of times each distinct word $w$ appears is given by $x_w$. We want to apply a version of Laplace smoothing that estimates a word's probability as:<br>

$$\frac{x_w + \alpha}{N + \alpha d}$$

for some constant $\alpha$ (Laplace recommended $\alpha = 1$, but other values are possible.) In the following problems, assume $N$ is 100,000, $d$ is 10,000 and $\alpha$ is 2.<br>

1.  Give both the unsmoothed maximum likelihood probability estimate and the Laplace smoothed estimate of a word that appears 1,000 times in the corpus.<br>

2.  Do the same for a word that does not appear at all.<br>

3.  You are running a Naive Bayes text classifier with Laplace Smoothing, and you suspect that you are overfitting the data. How would you increase or decrease the parameter $\alpha$?<br>

4.  Could increasing $\alpha$ increase or decrease training set error? Increase or decrease validation set error?
