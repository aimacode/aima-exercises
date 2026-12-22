The basic axiom to use here is the definition of conditional probability:

**a.** We have

$$\mathbf{P}(A,B | E) = \frac{\mathbf{P}(A,B,E)}{\mathbf{P}(E)}$$

and

$$\mathbf{P}(A|B,E)\mathbf{P}(B|E) = \frac{\mathbf{P}(A,B,E)}{\mathbf{P}(B,E)} \frac{\mathbf{P}(B,E)}{\mathbf{P}(E)} = \frac{\mathbf{P}(A,B,E)}{\mathbf{P}(E)}$$

hence

$$\mathbf{P}(A,B | E) = \mathbf{P}(A|B,E) \mathbf{P}(B|E)$$

**b.** The derivation here is the same as the derivation of the simple version of Bayes' rule in the chapter. First we write down the dual form of the conditionalized product rule, simply by switching $A$ and $B$ in the above derivation:

$$\mathbf{P}(A,B | E) = \mathbf{P}(B|A,E) \mathbf{P}(A|E)$$

Therefore the two right-hand sides are equal:

$$\mathbf{P}(B|A,E) \mathbf{P}(A|E) = \mathbf{P}(A|B,E) \mathbf{P}(B|E)$$

Dividing through by $\mathbf{P}(B|E)$ we get

$$\mathbf{P}(A|B,E) = \frac{\mathbf{P}(B|A,E) \mathbf{P}(A|E)}{\mathbf{P}(B|E)}$$
