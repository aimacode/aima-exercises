With a unigram model the probability of a segmentation $w_1 \ldots w_k$ is $\prod_i P(w_i)$, and the best segmentation of the prefix $text[0{:}i]$ is the best segmentation of some shorter prefix $text[0{:}j]$ followed by the single word $text[j{:}i]$. This gives a Viterbi-style dynamic program over the $n+1$ split points, $O(nL)$ with $L$ the maximum word length. Words never seen in training need a small nonzero probability that decreases quickly with length, otherwise the program either fails or prefers to glue many letters into one unknown "word".

```python
import math
import re
from collections import Counter

def train(text):
    counts = Counter(re.findall(r'[a-z]+', text.lower()))
    total = sum(counts.values())
    def P(w):
        return counts[w] / total if w in counts else 10 / (total * 10 ** len(w))
    return P

def segment(text, P, max_len=20):
    """Return the most probable list of words whose concatenation is text."""
    n = len(text)
    best = [0.0] + [-math.inf] * n       # best[i]: log-probability of text[:i]
    start = [0] * (n + 1)                # start[i]: where the last word of text[:i] begins
    for i in range(1, n + 1):
        for j in range(max(0, i - max_len), i):
            score = best[j] + math.log(P(text[j:i]))
            if score > best[i]:
                best[i], start[i] = score, j
    words, i = [], n
    while i > 0:
        words.insert(0, text[start[i]:i])
        i = start[i]
    return words
```

(aima-python has the same algorithm, with probabilities instead of logarithms, as `viterbi_segment(text, P)` with a `UnigramWordModel`.) Trained on about 820,000 words of English text (the novels and essays in `EN-text` of aima-data, i.e., `flatland`, `pride`, `sense`, `federalist` and `zola`, together with the e-mails of `spam.txt`), it gives

```
thelongestlistofthelongeststuffatthelongestdomainnameatlonglast
-> the longest list of the longest stuff at the longest domain name at long last
itisatruthuniversallyacknowledged -> it is a truth universally acknowledged
wheninthecourseofhumanevents      -> when in the course of human events
choosespain                       -> choose spain
expertsexchange                   -> expert s exchange
```

The last example shows the limits of a unigram model and of a small corpus: neither "experts" nor "expert" occurs in the training text, and since the probability of an unknown word decreases with its length, while "s" is frequent (from tokens like "it's" split at the apostrophe), "expert s exchange" wins; without `spam.txt` (about 630,000 words) the segmentation is "experts exchange", although "expert sex change" is also a valid reading. A bigram model, $P(w_1\ldots w_k) = \prod_i P(w_i \mid w_{i-1})$, fixes many such errors; the dynamic program is the same except that the state must also record the last word, i.e., the table is indexed by (position, last word), exactly as in the Viterbi algorithm for HMMs. For the ".com" in the URL one first strips the known suffix, which is not a word to be segmented.
