If attribute $A$ splits the $N$ examples into subsets of sizes $N_1, \ldots, N_d$, its intrinsic information is the entropy of the distribution of its own values,

$$\text{SplitInfo}(A) = -\sum_{k=1}^{d} \frac{N_k}{N} \log_2 \frac{N_k}{N},$$

and the gain ratio is $\text{Gain}(A) / \text{SplitInfo}(A)$. An attribute with a distinct value on each example has $\text{SplitInfo} = \log_2 N$, the largest possible value, which offsets its spurious gain. In DECISION-TREE-LEARNING only the choice of the attribute changes:

```python
def split_information(attr, examples):
    return information_content([sum(e[attr] == v for e in examples)
                                for v in {e[attr] for e in examples}])

def gain_ratio(attr, examples):
    split = split_information(attr, examples)
    return information_gain(attr, examples) / split if split > 0 else 0

def choose_attribute(attrs, examples):
    return argmax_random_tie(attrs, key=lambda a: gain_ratio(a, examples))
```

where an attribute that takes a single value on the examples (split information 0) is given ratio 0, since it does not split them at all.

On the 12 restaurant examples with an extra attribute ID, distinct for each example, the plain gain picks ID at the root, since it has gain 1 bit (the whole entropy of the class) against 0.541 of Patrons. The gain ratio of ID is $1/\log_2 12 \approx 0.279$, while that of Patrons is $0.541/1.459 \approx 0.371$ (the split information being $B(2/12, 4/12, 6/12)$), and therefore Patrons is chosen at the root. However, in the Full branch, which holds 6 examples, ID comes back with ratio $B(2/6)/\log_2 6 \approx 0.355$, larger than that of any real attribute. This is the reason why Quinlan's C4.5 applies the gain ratio only to the attributes whose gain is at least the average gain of the candidates (a test that also avoids favoring an attribute only because its split information is small).
