**Corpus and counts.** I used the two Jane Austen novels in aima-data (*Pride and Prejudice* and *Sense and Sensibility*), lowercased and split into words made of letters (with internal apostrophes, as in "i'd"): 241,999 tokens and 8,467 distinct words. The first 90% (217,799 tokens) is the training set and the last 10% is held out for perplexity. On the training set there are 8,110 distinct words, 2,856 of which occur only once, 84,321 distinct bigrams and 174,974 distinct trigrams. The most frequent words are *the* (7,589), *to*, *of*, *and*, *her*, *i*, *a*, *in*, *was*, *she*; the most frequent bigrams *of the*, *to be*, *in the*, *i am*, *of her*; the most frequent trigrams *i am sure* (131), *as soon as*, *i do not*, *she could not*, *in the world*.

```python
import random
import re
from collections import Counter, defaultdict

words = re.findall(r"[a-z]+(?:'[a-z]+)?", text.lower())   # text: the whole corpus
cut = int(0.9 * len(words))
train, test = words[:cut], words[cut:]
c1 = Counter(train)
c2 = Counter(zip(train, train[1:]))
c3 = Counter(zip(train, train[1:], train[2:]))

def generate(counts, n, length=100):
    """Sample words from an n-gram model given its n-gram counts."""
    if n == 1:
        return random.choices(list(counts), list(counts.values()), k=length)
    following = defaultdict(Counter)
    for gram, c in counts.items():
        following[gram[:-1]][gram[-1]] += c
    out = list(random.choice(list(following)))
    while len(out) < length:
        nxt = following.get(tuple(out[-(n - 1):]))
        if not nxt:                            # dead end: restart from a random context
            out += list(random.choice(list(following)))
            continue
        out.append(random.choices(list(nxt), list(nxt.values()))[0])
    return out[:length]
```

**Generated text** (first words of each 100-word sample):

- unigram: *other give she few get a and repeated said some beamed with politeness are we little manner civility which behaviour did a without lucas day by sent with brought proved arrival visitors me suppose was delivered exceedingly in must so ...*
- bigram: *sincere affection of the foot of them that in somersetshire if i dare say so worried down to acknowledge to dine with his entreaties all his account to elinor saw it came to perceive that his last ten thousand pounds she spoke ...*
- trigram: *a strong impulse of the ladies had passed he thought of my ever seeing a confirmation of it she replied has very good character was decided he was with them to their sister that he did i should feel in one individual change the effect was very much flattered by his present lady three daughters married ...*

The unigram text has the right vocabulary and word frequencies but no syntax at all. The bigram text is locally grammatical over 2 to 4 words ("to dine with his entreaties", "his last ten thousand pounds") but wanders aimlessly. The trigram text reads like Austen over stretches of 5 to 8 words and is often grammatical across them ("he was very much flattered by his present lady"), but it still has no meaning or coherence across sentences, and with only 200,000 words many trigram contexts have a single continuation, so long stretches are copied verbatim from the novels.

**Perplexity.** $PP = P(w_1 \ldots w_N)^{-1/N} = 2^{-\frac{1}{N}\sum_i \log_2 P(w_i \mid w_{i-n+1:i-1})}$, computed on the held-out 10% (24,200 words). The maximum-likelihood models give probability 0 to unseen words and n-grams, hence infinite perplexity, so they must be smoothed: the unigram model with add-one smoothing (an extra entry for unknown words), and the bigram and trigram models by linear interpolation with the lower-order ones.

| model | test perplexity | training perplexity (unsmoothed ML) |
|---|---|---|
| unigram (add-one) | 640 | 567 |
| bigram, $0.5P_1 + 0.5P_2$ | 310 | 52 |
| bigram with add-one smoothing | 1550 | |
| trigram, $0.4P_1 + 0.5P_2 + 0.1P_3$ | 298 | 4.9 |
| trigram, $0.1P_1 + 0.3P_2 + 0.6P_3$ | 511 | |

On the training data the perplexity falls dramatically with $n$, but that only measures memorization: a trigram model of 200,000 words is almost a copy of the text. On held-out text the bigram model halves the unigram perplexity, while the trigram model helps only a little, and only if the trigram weight is kept small; most test trigrams were never seen in training. The table also shows that add-one smoothing is a poor choice for bigrams (it gives far too much mass to unseen pairs, and is worse than the unigram model). With a corpus of tens of millions of words, or better smoothing such as Kneser–Ney, the trigram model would clearly beat the bigram one.
