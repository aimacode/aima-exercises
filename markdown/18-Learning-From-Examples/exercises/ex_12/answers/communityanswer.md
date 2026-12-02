**a.** The classifier returns a distribution over the classes instead of a single class. At a test on an attribute whose value is known it follows the corresponding branch; at a test on a missing attribute it follows all the branches, weighting each by the fraction of the training examples reaching that node which take the corresponding value. The distributions of the leaves reached are then added up, each multiplied by the product of the weights along its path. The training examples reaching each node are needed for the weights, and they are recovered here by filtering the training set along the path (a tree could equally store the counts in its nodes):

```python
def classify_with_missing(tree, example, examples):
    """Class weights for an example whose missing values are None; examples are the
    training examples that reach this node."""
    if isinstance(tree, DecisionLeaf):
        return {tree.result: 1.0}
    value = example[tree.attr]
    if value is not None:
        return classify_with_missing(tree.branches[value], example,
                                     [e for e in examples if e[tree.attr] == value])
    weights = {}
    for v, subtree in tree.branches.items():
        reaching = [e for e in examples if e[tree.attr] == v]
        if reaching:
            for c, w in classify_with_missing(subtree, example, reaching).items():
                weights[c] = weights.get(c, 0) + w * len(reaching) / len(examples)
    return weights
```

The predicted class is the one of largest weight. For instance, with the tree of figure 18.6 (Patrons at the root, with None $\to$ No, Some $\to$ Yes, and below Full the tests on Hungry and then on Type), the example $\textbf{x}_1$ with the value of Patrons removed reaches the three branches with weights $2/12$, $4/12$ and $6/12$. In the Full subtree its other attributes (Hungry = Yes, Type = French) lead to the leaf Yes, and therefore the classifier returns Yes with weight $10/12 = 5/6$ and No with weight $1/6$ (while the complete $\textbf{x}_1$, with Patrons = Some, is classified as Yes). It is worth noting that no training example reaches the leaf French, and that below Full five attributes (Hungry, Price, Reservation, Type and WaitEstimate) tie with gain 0.252. A tree that tests Type there sends $\textbf{x}_1$ to No, together with $\textbf{x}_5$ (the only French restaurant in the Full branch), and gives Yes with weight $4/12$ only.

**b.** During construction an example $\textbf{x}$ with a missing value of attribute $A$ is split into fractional examples, one per value $v_k$ of $A$, with weight $w(\textbf{x})\,p_k$, where $p_k$ is the frequency of $v_k$ among the examples of $C$ in which $A$ is known. The class counts of the entropy and the sizes of the branches then become sums of weights, which gives

$$\text{Gain}(A) = B\left(\frac{W_+}{W}\right) - \sum_k \frac{W_k}{W}\, B\left(\frac{W_{k,+}}{W_k}\right),$$

where $W$ is the total weight of $C$, $W_k$ the weight sent to branch $k$ and $W_+$, $W_{k,+}$ the corresponding weights of the positive examples. The same weights are carried into the subtrees, where the recursion works on weighted examples (and the counts in part (a) become sums of weights as well); the function below computes the gain at the root, where every example has weight 1.

```python
def weighted_gain(examples, attr, target=-1):
    known = [e for e in examples if e[attr] is not None]
    values = sorted({e[attr] for e in known})
    classes = sorted({e[target] for e in examples})
    parts = {v: dict.fromkeys(classes, 0.0) for v in values}
    for e in examples:
        for v in values:
            parts[v][e[target]] += (e[attr] == v) if e[attr] is not None else \
                sum(k[attr] == v for k in known) / len(known)
    before = information_content([sum(e[target] == c for e in examples) for c in classes])
    return before - sum(sum(p.values()) / len(examples) * information_content(list(p.values()))
                        for p in parts.values())
```

On the restaurant data, removing the value of Patrons from $\textbf{x}_1$ (a positive example) spreads it over None, Some and Full with weights $2/11$, $3/11$ and $6/11$, the frequencies among the other 11 examples. The gain of Patrons drops from 0.541 to 0.399 bits, since the fractions of $\textbf{x}_1$ sent to None and Full make those branches impure. Quinlan's C4.5 also multiplies the gain by the fraction of examples in which the attribute is known, which penalizes attributes that are often missing (a refinement that the exercise does not require).
