Since the 100 examples have the same input, the network produces the same output $o$ on all of them, whatever its weights, and the training error depends on the weights only through $o$. With the squared error used by back-propagation,

$$E(o) = 80\,(1 - o)^2 + 20\,(0 - o)^2, \qquad \frac{dE}{do} = -160\,(1 - o) + 40\,o = 200\,o - 160,$$

which vanishes at $o = 0.8$, the minimum of the (convex) function $E$. Hence, at the global optimum the network predicts 0.8 for this example, i.e., the fraction of the cases in which the output is 1, which is the estimate of $P(y = 1 \mid \textbf{x})$ (with the cross-entropy loss $-80 \log o - 20 \log(1 - o)$ the optimum is again $o = 0.8$). A sigmoid output reaches this value with a finite weighted input, $\ln 4 \approx 1.386$, and therefore the optimum is attained; for instance, a network with one sigmoid output per class trained for 60 epochs on these examples gives about 0.79 and 0.21 for the two classes.
