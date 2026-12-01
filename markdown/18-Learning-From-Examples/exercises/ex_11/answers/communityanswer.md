**a.** The two-input XOR, $y = A_1 \oplus A_2$, with each of the four input combinations repeated 10 times, is such a data set. Each value of either attribute leaves 10 positive and 10 negative examples, and therefore the information gain of both attributes at the root is 0, whereas the tree that tests $A_1$ and then $A_2$ has depth 2 and is consistent with all 40 examples.

The total deviation $\Delta = \sum_k \sum_c (n_{c,k} - \hat n_{c,k})^2 / \hat n_{c,k}$ (where $n_{c,k}$ is the number of examples of class $c$ in branch $k$ and $\hat n_{c,k}$ the number expected from the class proportions of the parent) is $\Delta = 0$ at the root, since each branch has the same proportions as the parent. At each of the two nodes below it, instead, each branch holds 10 examples of one class where 5 of each were expected, and therefore $\Delta = 2\,(5^2/5 + 5^2/5) = 20$. With one degree of freedom the 5% critical value is 3.84. Applied top down, $\chi^2$ pruning rejects the split at the root as not significant and returns a single leaf (with a 20/20 tie in the majority vote, i.e., an error of 50%), and the relevant splits below are never reached. Applied bottom up, the tree is grown first, the two lower nodes are kept since $20 > 3.84$, and the root is not a candidate for pruning, because only nodes whose children are all leaves are examined; hence, the consistent tree of depth 2 survives.

This is the reason why pruning is usually applied bottom up after growing the whole tree: an attribute that is useful only in combination with another (as in XOR or parity) shows no deviation on its own.

**b.** The deviation is computed from the class counts of each branch. Pruning replaces a node whose children are all leaves by the majority leaf when $\Delta$ is below the critical value of the $\chi^2$ distribution with $(v - 1)(c - 1)$ degrees of freedom ($v$ values of the attribute, $c$ classes):

```python
from scipy.stats import chi2

def deviation(examples, attr, target):
    classes = {e[target] for e in examples}
    delta = 0
    for v in {e[attr] for e in examples}:
        part = [e for e in examples if e[attr] == v]
        for c in classes:
            expected = sum(e[target] == c for e in examples) * len(part) / len(examples)
            delta += (sum(e[target] == c for e in part) - expected) ** 2 / expected
    return delta

def chi2_prune(tree, examples, target, level=0.05):
    """Bottom-up pruning of a tree built by DECISION-TREE-LEARNING."""
    if isinstance(tree, DecisionLeaf):
        return tree
    for v, sub in tree.branches.items():
        tree.branches[v] = chi2_prune(sub, [e for e in examples if e[tree.attr] == v], target, level)
    if all(isinstance(sub, DecisionLeaf) for sub in tree.branches.values()):
        classes = {e[target] for e in examples}
        dof = (len({e[tree.attr] for e in examples}) - 1) * (len(classes) - 1)
        if dof == 0 or deviation(examples, tree.attr, target) < chi2.ppf(1 - level, dof):
            return DecisionLeaf(max(classes, key=lambda c: sum(e[target] == c for e in examples)))
    return tree
```

Since a pruned node may turn its parent into a node whose children are all leaves, the recursion examines the parent after its children, as the bottom-up order requires.
