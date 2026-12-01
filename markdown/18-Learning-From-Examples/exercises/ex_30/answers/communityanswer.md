A layered network can be stored as a list of layers, each a list of units, where every unit keeps (i) the units of the previous layer it is connected to, (ii) the weights of those connections, in the same order, (iii) its activation function and (iv) the value it computed last. The forward pass only needs (i) to (iii); back-propagation also needs (iv), since the derivative of the sigmoid at a unit is $a(1 - a)$ in terms of its output $a$, and the error term $\Delta$ of each unit, which can be kept in a further field or in a list parallel to the layers. A constant bias is modeled as an extra input fixed at 1 (or as a weight $w_0$ in each unit).

```python
class Unit:
    def __init__(self, activation=sigmoid):
        self.inputs = []          # units of the previous layer
        self.weights = []         # one weight per input
        self.activation = activation
        self.value = None         # output of the last forward pass
        self.delta = None         # error term of the last backward pass

def network(input_units, hidden_layer_sizes, output_units, activation=sigmoid):
    sizes = [input_units] + hidden_layer_sizes + [output_units]
    net = [[Unit(activation) for _ in range(size)] for size in sizes]
    for previous, layer in zip(net, net[1:]):
        for unit in layer:
            unit.inputs = list(previous)
            unit.weights = [0.0] * len(previous)
    return net

def neural_network_output(example, net):
    for unit, x in zip(net[0], example):          # the input layer copies the example
        unit.value = x
    for layer in net[1:]:                         # each layer from the previous one
        for unit in layer:
            in_j = sum(w * i.value for w, i in zip(unit.weights, unit.inputs))
            unit.value = unit.activation(in_j)
    return [unit.value for unit in net[-1]]
```

This is the same layout as `network` and `NNUnit` in aima-python's `learning.py`, whose back-propagation reads the stored values in the backward pass. For instance, with two inputs, two sigmoid hidden units with weights $(1, 1)$ and $(1, -1)$, and one sigmoid output with weights $(1, -1)$, the input $(1, 1)$ gives hidden values $g(2) \approx 0.881$ and $g(0) = 0.5$ and the output $g(0.381) \approx 0.594$, while the input $(1, 0)$ gives two equal hidden values $g(1)$ and the output $g(0) = 0.5$.
