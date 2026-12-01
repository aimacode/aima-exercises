The number of hidden units is a hyperparameter, and it can be chosen as any other. For each candidate size $h$ one estimates the generalization error by $k$-fold cross-validation, training a network with $h$ hidden units on $k - 1$ folds and measuring its error on the remaining one. Then one takes the size with the smallest average validation error and retrains the network with that size on all the data (this is the procedure CROSS-VALIDATION-WRAPPER of the chapter, with the size of the network in place of the size of the tree).

```python
def choose_hidden_units(dataset, sizes, k=5):
    def learner(data, h):
        return NeuralNetLearner(data, [h], learning_rate=0.15, epochs=30)
    errors = {h: cross_validation(learner, dataset, h, k=k)[1] for h in sizes}
    best = min(errors, key=errors.get)
    return best, errors
```

The 12 examples of Figure 18.3 are too few for this, since with 3 examples per validation fold the estimates differ only by the noise of single examples. The experiment therefore uses, as the figure does, 100 examples generated at random and labeled by the tree of Figure 18.2, with one 0/1 input per value of each attribute (26 inputs in all), because the integer codes of a multivalued attribute such as Type would impose an order that does not exist. With 5-fold cross-validation, 30 epochs of back-propagation and learning rate 0.15, the validation errors are

| hidden units | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| validation error | 0.56 | 0.11 | 0.08 | 0.12 |

and therefore 3 hidden units are chosen. One unit is clearly too few (its training error is also 0.47), while beyond 2 units the training error is near 0 and the validation errors differ by one or two examples per fold. A longer run (10-fold cross-validation averaged over 3 shuffles of the data, 50 epochs) gives validation errors between 0.093 and 0.113 for all sizes from 3 to 8, against 0.53 for 1 unit and 0.14 for 2. The size thus matters little once it is large enough: the four hidden units of the figure are a reasonable choice, and the differences among the sizes from 3 up are probably within the noise of the estimate.
