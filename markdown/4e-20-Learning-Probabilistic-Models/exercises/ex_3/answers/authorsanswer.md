1.  (i) Graph structure: a Naive Bayes net with the class (spam or ham) as the root and three leaves ($H$, $W$, $E$).

    (ii) Letting $i\in\{1,\dots,23\}$, $j\in\{K,S\}$, $c\in\{spam,ham\}$, we have the following parameters:

    - $\theta_{spam}$
    - $\theta_{H,i,c}$
    - $\theta_{W,c}$
    - $\theta_{E,j,c}$

    Note that to parametrize a distribution over 24 hours, we only need 23 parameters; and to parametrize a distribution over 3 sender categories, we only need 2 parameters (since the last class in both distributions is forced to take on the value that ensures the entire CPT sums to 1).

    (iii) Size of the set of parameters: $1 + 23 \cdot 2 + 2 + 2 \cdot 2 = 53$.

2.  - $\theta_{spam} = \frac{1}{3}$
    - $\theta_{H,3,spam} = 1$
    - $\theta_{H,14,ham} = \frac{1}{2}$
    - $\theta_{H,15,ham} = \frac{1}{2}$
    - $\theta_{W,spam} = 1$
    - $\theta_{E,S,spam} = 1$
    - $\theta_{E,K,ham} =1$

    All the other parameters are 0.

3.  Both assign a likelihood of zero, so no prediction is specified by the maximum likelihood parameters.

4.  (i) Graph structure: An HMM, except that there are three observations at each node.

    (ii) Parameters: Add 2 parameters: transition to spam from spam and from ham.

    (iii) Size of the set of parameters: Add 2 to the expression in the first question.
