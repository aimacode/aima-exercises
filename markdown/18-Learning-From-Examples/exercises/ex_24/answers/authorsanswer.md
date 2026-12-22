XOR (in fact any Boolean function) is easiest to construct using step-function units. Because XOR is not linearly separable, we will need a hidden layer. It turns out that just one hidden node suffices. To design the network, we can think of the XOR function as OR with the AND case (both inputs on) ruled out. Thus the hidden layer computes AND, while the output layer computes OR but weights the output of the hidden node negatively. The network shown in the figure below does the trick.

<figure id="XOR-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/XOR.svg" alt="XOR-figure" style="max-width:100%">
  <figcaption><center><b>A network of step-function neurons that computes the XOR function.</b></center></figcaption>
</figure>
