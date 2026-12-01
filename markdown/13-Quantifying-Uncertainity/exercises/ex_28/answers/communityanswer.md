**a.** The model has the variable $Category$, whose values are the categories, and one Boolean variable $W_j$ for each word $j$ of the vocabulary, true when the word occurs in the document. Its parameters are estimated by counting in the training set of $N$ documents: if $N_c$ documents belong to category $c$, and $N_{c,j}$ of them contain the word $j$, then

$$P(Category = c) = \frac{N_c}{N},\qquad P(W_j = true \mid Category = c) = \frac{N_{c,j} + 1}{N_c + 2},$$

where the second estimate is smoothed (Laplace's add-one rule), so that a word never seen in a category in the training set does not get probability 0, which would rule out the category for any document containing it.

**b.** For a new document, one computes for each category $c$

$$P(c \mid w_1, \ldots, w_n) = \alpha\, P(c) \prod_j P(W_j = w_j \mid c),$$

where $w_j$ is true or false according to whether the word $j$ occurs in the document, and assigns the document to the category with the largest value. In practice one sums logarithms, to avoid underflow with large vocabularies. For example, with the vocabulary $ball$, $goal$, $team$, $vote$, $party$, $law$ and three training documents per category ("ball goal team", "goal team", "ball team" for sport; "vote party", "party law", "vote law party" for politics), the document "ball goal" is classified as sport and the document "vote law" as politics.

**c.** The assumption is not true: words are strongly correlated (e.g., "Hong" and "Kong", or "machine" and "learning"), and documents of the same category on the same topic share words that the model treats as independent evidence, so that the posterior probabilities are overconfident (often very close to 0 or 1). However, the classification only depends on which category has the largest posterior, which is often right even when the probabilities are wrong, and naive Bayes is a simple, fast and surprisingly accurate text classifier; models that take correlations into account (or discriminative models such as logistic regression) do better when there is enough data.
