This question is essentially previewing material in Chapter 23, but students should have little difficulty in figuring out how to estimate a conditional probability from complete data.

**a.** The model consists of the prior probability $\mathbf{P}(Category)$ and the conditional probabilities $\mathbf{P}(Word_i|Category)$. For each category $c$, $\mathbf{P}(Category= c)$ is estimated as the fraction of all documents that are of category $c$. Similarly, $\mathbf{P}(Word_i= true|Category= c)$ is estimated as the fraction of documents of category $c$ that contain word $i$.

**b.** Apply Bayes' rule with the naive Bayes assumption, $\mathbf{P}(Category|Word_1,\ldots,Word_n) = \alpha\,\mathbf{P}(Category)\prod_i \mathbf{P}(Word_i|Category)$, and choose the most likely category. Here, every evidence variable is observed, since we can tell if any given word appears in a given document or not.

**c.** The independence assumption is clearly violated in practice. For example, the word pair "artificial intelligence" occurs more frequently in any given document category than would be suggested by multiplying the probabilities of "artificial" and "intelligence".
