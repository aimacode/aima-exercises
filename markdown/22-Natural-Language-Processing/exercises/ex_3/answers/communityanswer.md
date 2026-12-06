As corpus I took *Pride and Prejudice* (the file `EN-text/pride.txt` of aima-data), tokenized by `words` of aima-python, which lowercases the text and keeps the maximal runs of letters and digits (and therefore drops punctuation and formatting). This gives $N = 122826$ tokens of $V = 6325$ distinct words; the most frequent are *the* (4330), *to* (4162), *of* (3609), *and* (3585) and *her* (2228), and 2425 words occur only once.

Since Zipf's law is a straight line of slope $-1$ on the log-log graph, a natural error measure is the squared distance between the two lines in logarithmic scale,

$$E(\alpha) = \sum_{I} \big(\log f_I - \log(\alpha/I)\big)^2\ ,$$

which weighs the relative error at each rank in the same way (a measure on $f_I$ itself would be dominated by the first few ranks). Setting $dE/d\alpha = 0$ gives the geometric mean

$$\log \alpha^* = \frac{1}{n}\sum_{I} \log(I\, f_I)\ .$$

Over all the 6325 ranks one gets $\alpha^* \approx 7638$. However, this value is dragged down by the long tail of the ranking: the 2425 words seen once share the frequency 1 while their ranks run from 3901 to 6325, and there $I f_I$ falls well below its value in the middle of the curve, where the law is meant to hold. Restricting the sum to the ranks from 10 to 1000, as the statement of the law suggests, gives $\alpha^* \approx 14864$ (i.e., $\alpha^*/N \approx 0.12$ as relative frequency), and then

| $I$ | $f_I$ | $\alpha^*/I$ |
|---|---|---|
| 1 | 4330 | 14864 |
| 10 | 1710 | 1486 |
| 100 | 191 | 149 |
| 1000 | 12 | 15 |

The fit is fair in the middle range, where the ratio $f_I / (\alpha^*/I)$ stays between 0.79 and 1.50, while the first few words are far less frequent than $\alpha^*/I$ predicts. Also, a free regression of $\log f_I$ on $\log I$ over the same ranks gives a slope of $-1.13$, somewhat steeper than the $-1$ of Zipf. Thus, on the log-log graph of $f_I$ and $\alpha^*/I$ against $I$, the data follow the straight line from about rank 10 to rank 1000 and lie below it at the top of the ranking; they end in a staircase of ties (the words seen 1, 2 and 3 times) that drops below the line in the last thousands of ranks.
