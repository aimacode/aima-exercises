Using a unigram language model, the probability of a segmentation of a string $s_{1:N}$ into $k$ nonempty words $s = w_1\dots w_k$ is $\prod_{i=1}^{k} P_{lm}(w_i)$ where $P_{lm}$ is the unigram language model. This is not normalized without a distribution over the number of words $k$, but let's ignore this for now.

To see that we can find the most probable segmentation of a string by dynamic programming, let $p(i)$ be the maximum probability of any segmentation of $s_{i:N}$ into words. Then $p(N+1)=1$ and

$$p(i) = \max_{j=i,\dots,N} P_{lm}(s_{i:j})\,p(j+1)$$

because any segmentation of $s_{i:N}$ starts with a single word spanning $s_{i:j}$ and a segmentation of the rest of the string $s_{j+1:N}$. Because we are using a unigram model, the optimal segmentation of $s_{j+1:N}$ does not depend on the earlier parts of the string.

Using the techniques of this chapter to form a unigram model accessed by the function `prob_word(word)`, the following Python code solves the above dynamic program to output an optimal segmentation:

```python
def segment(text):
    length = len(text)
    max_prob = [0] * (length+1)
    max_prob[length] = 1
    split_idx = [-1] * (length+1)
    for start in range(length,-1,-1):
        for split in range(start+1,length+1):
            p = max_prob[split] * prob_word(text[start:split])
            if p > max_prob[start]:
                max_prob[start] = p
                split_idx[start] = split
    i = 0
    words = []
    while i < length:
        words.append(text[i:split_idx[i]])
        i = split_idx[i]
        if i == -1:
            return None  # for text with zero probability
    return words
```

One difficulty is dealing with unknown words. Should a word have probability zero just because it was not seen in the training corpus? If not, what probability should it have? Simple Laplace smoothing would not work well for this application, because the word consisting of the entire input would get the same probability as all other unknown words. The language model should assign probabilities to unknown words based on their length. One natural option is to fit an exponential distribution to the word lengths of a corpus. Alternatively, one could learn a distribution over the number of words in a string based on its length, add a $P(k)$ term to the probability of a segmentation, and modify the dynamic program to handle this (i.e., to compute $p(i,k)$ the maximum probability of segmenting $s_{i:N}$ into $k$ words).

Another implementation is discussed at [norvig.com/ngrams/ch14.pdf](https://norvig.com/ngrams/ch14.pdf).
