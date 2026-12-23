**a.** Consider the ideal case in which the bags were infinitely large so there is no statistical fluctuation in the sample. With two attributes (say, $\mathit{Flavor}$ and $\mathit{Wrapper}$), we have five unknowns: $\theta$ gives the relative sizes of the bags, $\theta_{F1}$ and $\theta_{F2}$ give the proportion of cherry candies in each bag, and $\theta_{W1}$ and $\theta_{W2}$ give the proportion of red wrappers in each bag. In the data, we observe just the flavor and wrapper for each candy; there are four combinations, so three independent numbers can be obtained. This is not enough to recover five unknowns. With three attributes, there are eight combinations and seven numbers can be obtained, enough to recover the seven parameters.

**b.** The computation for $\theta^{(1)}$ has eight nearly identical expressions and calculations, one for each combination of flavor, wrapper, and holes. Starting from $\theta^{(0)} = 0.6$, $\theta_{F1}^{(0)} = \theta_{W1}^{(0)} = \theta_{H1}^{(0)} = 0.6$, and $\theta_{F2}^{(0)} = \theta_{W2}^{(0)} = \theta_{H2}^{(0)} = 0.4$, the contribution of the 273 red-wrapped cherry candies with holes is

$$\frac{273}{1000}\cdot\frac{\theta_{F1}^{(0)} \theta_{W1}^{(0)} \theta_{H1}^{(0)} \theta^{(0)}} {\theta_{F1}^{(0)} \theta_{W1}^{(0)} \theta_{H1}^{(0)} \theta^{(0)} + \theta_{F2}^{(0)} \theta_{W2}^{(0)} \theta_{H2}^{(0)} (1- \theta^{(0)})} = \frac{273}{1000}\cdot\frac{0.6^4}{0.6^4+0.4^4} = 0.2280\ ,$$

and adding the eight contributions gives $\theta^{(1)} = 0.6124$. The new value $\theta_{F1}^{(1)}$ is the expected number of cherry candies from bag 1 (the sum over the four cherry categories of the count times $P(\mathit{Bag}= 1 \,|\, \mathit{Flavor}= \mathit{cherry},\mathit{Wrapper},\mathit{Holes})$) divided by the expected number of candies from bag 1, $1000\,\theta^{(1)}$, and similarly for the other parameters. The final answers, given in Section 20.3.2, are

$$\theta^{(1)} = 0.6124,\ \theta_{F1}^{(1)} = 0.6684,\ \theta_{W1}^{(1)} = 0.6483,\ \theta_{H1}^{(1)} = 0.6558,\ \theta_{F2}^{(1)} = 0.3887,\ \theta_{W2}^{(1)} = 0.3817,\ \theta_{H2}^{(1)} = 0.3827\ .$$

**c.** Consider the contribution to the update for $\theta$ from the 273 red-wrapped cherry candies with holes:

$$\frac{273}{1000}\cdot\frac{\theta_{F1}^{(0)} \theta_{W1}^{(0)} \theta_{H1}^{(0)} \theta^{(0)}} {\theta_{F1}^{(0)} \theta_{W1}^{(0)} \theta_{H1}^{(0)} \theta^{(0)} + \theta_{F2}^{(0)} \theta_{W2}^{(0)} \theta_{H2}^{(0)} (1- \theta^{(0)})}$$

If all of the seven named parameters have value $p$, this reduces to

$$\frac{273}{1000}\cdot\frac{p^4} {p^4 + p^3(1-p)} = \frac{273p}{1000}$$

with similar results for the other candy categories. Thus, the new value for $\theta^{(1)}$ just ends up being $1000p/1000 = p$.

We can check the expression for $\theta_{F1}$ too; for example, the 273 red-wrapped cherry candies with holes contribute an expected count of

$$\begin{aligned} & 273 P(\mathit{Bag}= 1 \,|\, \mathit{Flavor}= \mathit{cherry},\mathit{Wrapper}=\mathit{red},\mathit{Holes}= 1)\\ &= 273 \frac{\theta_{F1} \theta_{W1} \theta_{H1} \theta} {\theta_{F1} \theta_{W1} \theta_{H1} \theta + \theta_{F2} \theta_{W2} \theta_{H2} (1- \theta)} = 273p \end{aligned}$$

and the 90 green-wrapped cherry candies with no holes contribute an expected count of

$$\begin{aligned} & 90 P(\mathit{Bag}= 1 \,|\, \mathit{Flavor}= \mathit{cherry},\mathit{Wrapper}=\mathit{green},\mathit{Holes}= 0)\\ &= 90 \frac{\theta_{F1}(1- \theta_{W1})(1- \theta_{H1}) \theta} {\theta_{F1} (1-\theta_{W1})(1- \theta_{H1}) \theta + \theta_{F2} (1-\theta_{W2})(1- \theta_{H2}) (1- \theta)} \\ &= 90p^2(1-p)^2/p(1-p)^2 = 90p\ . \end{aligned}$$

Continuing, we find that the new value for $\theta_{F1}$ is $560p/1000p = 0.56$, the proportion of cherry candies in the entire sample.

For $\theta_{F2}$, the 273 red-wrapped cherry candies with holes contribute an expected count of

$$\begin{aligned} & 273 P(\mathit{Bag}= 2 \,|\, \mathit{Flavor}= \mathit{cherry},\mathit{Wrapper}=\mathit{red},\mathit{Holes}= 1)\\ &= 273 \frac{\theta_{F2} \theta_{W2} \theta_{H2} (1-\theta)} {\theta_{F1} \theta_{W1} \theta_{H1} \theta + \theta_{F2} \theta_{W2} \theta_{H2} (1- \theta)} = 273(1-p) \end{aligned}$$

with similar contributions from the other cherry categories, so the new value is $560(1-p)/1000(1-p) = 0.56$, as for $\theta_{F1}$. Similarly, $\theta_{W1}^{(1)} = \theta_{W2}^{(1)} = 0.545$, the proportion of red wrappers in the sample, and $\theta_{H1}^{(1)} = \theta_{H2}^{(1)} = 0.550$, the proportion of candies with holes in the sample.

Intuitively, this makes sense: because the bag label is invisible, labels 1 and 2 are *a priori* indistinguishable; initializing all the conditional parameters to the same value (regardless of the bag) provides no means of breaking the symmetry. Thus, the symmetry remains.

On the next iteration, we no longer have all the parameters set to $p$, but we do know that, for example,

$$\theta_{F1} \theta_{W1} \theta_{H1} = \theta_{F2} \theta_{W2} \theta_{H2}$$

so those terms cancel top and bottom in the expression for the contribution of the 273 candies to $\theta_{F1}$, and once again the contribution is $273p$.

To cut a long story short, all the parameters remain fixed after the first iteration, with $\theta$ at its initial value $p$ and the other parameters at the corresponding empirical frequencies as indicated above.

**d.** This part takes some time but makes the abstract mathematical expressions in the chapter very concrete! The one concession to abstraction will be the use of symbols for the empirical counts, e.g.,

$$N_{cr1} = N(\mathit{Flavor}= \mathit{cherry},\mathit{Wrapper}=\mathit{red},\mathit{Holes}= 1) = 273\ .$$

with marginal counts $N_{c}$, $N_{r1}$, etc. Thus we have $\theta_{F1}^{(1)} = N_{c}/N = 560/1000$.

The log likelihood is given by

$$\begin{aligned} L(\mathbf{d}) &= \log P(\mathbf{d}) = \log \prod_j P(d_j) = \sum_j \log P(d_j) \\ &= N_{cr1} \log P(F= \mathit{cherry},W=\mathit{red},H= 1) + \\ & N_{lr1} \log P(F= \mathit{lime},W=\mathit{red},H= 1) + \\ & N_{cr0} \log P(F= \mathit{cherry},W=\mathit{red},H= 0) + \\ & N_{lr0} \log P(F= \mathit{lime},W=\mathit{red},H= 0) + \\ & N_{cg1} \log P(F= \mathit{cherry},W=\mathit{green},H= 1) + \\ & N_{lg1} \log P(F= \mathit{lime},W=\mathit{green},H= 1) + \\ & N_{cg0} \log P(F= \mathit{cherry},W=\mathit{green},H= 0) + \\ & N_{lg0} \log P(F= \mathit{lime},W=\mathit{green},H= 0) \end{aligned}$$

Each of these probabilities can be expressed in terms of the network parameters, giving the following expression for $L(\mathbf{d})$:

$$\begin{aligned} & N_{cr1} \log (\theta_{F1} \theta_{W1} \theta_{H1} \theta + \theta_{F2} \theta_{W2} \theta_{H2} (1-\theta)) + \\ & N_{lr1} \log ((1-\theta_{F1}) \theta_{W1} \theta_{H1} \theta + (1-\theta_{F2}) \theta_{W2} \theta_{H2} (1-\theta)) +\\ & N_{cr0} \log (\theta_{F1} \theta_{W1} (1- \theta_{H1}) \theta + \theta_{F2} \theta_{W2} (1- \theta_{H2}) (1-\theta)) + \\ & N_{lr0} \log ((1- \theta_{F1}) \theta_{W1} (1- \theta_{H1}) \theta + (1- \theta_{F2}) \theta_{W2} (1- \theta_{H2}) (1-\theta)) + \\ & N_{cg1} \log (\theta_{F1} (1- \theta_{W1}) \theta_{H1} \theta + \theta_{F2} (1- \theta_{W2}) \theta_{H2} (1-\theta)) + \\ & N_{lg1} \log ((1- \theta_{F1}) (1- \theta_{W1}) \theta_{H1} \theta + (1- \theta_{F2}) (1- \theta_{W2}) \theta_{H2} (1-\theta)) + \\ & N_{cg0} \log (\theta_{F1} (1- \theta_{W1}) (1- \theta_{H1}) \theta + \theta_{F2} (1- \theta_{W2}) (1- \theta_{H2}) (1-\theta)) + \\ & N_{lg0} \log ((1- \theta_{F1}) (1- \theta_{W1}) (1- \theta_{H1}) \theta + (1- \theta_{F2}) (1- \theta_{W2}) (1- \theta_{H2}) (1-\theta)) \end{aligned}$$

Hence ${\partial L}/{\partial \theta}$ is given by

$$\begin{aligned} & N_{cr1} \ \frac{\theta_{F1} \theta_{W1} \theta_{H1} - \theta_{F2} \theta_{W2} \theta_{H2}}{\theta_{F1} \theta_{W1} \theta_{H1} \theta + \theta_{F2} \theta_{W2} \theta_{H2} (1-\theta)} \\ & + N_{lr1} \ \frac{(1-\theta_{F1}) \theta_{W1} \theta_{H1} - (1-\theta_{F2}) \theta_{W2} \theta_{H2}}{(1-\theta_{F1}) \theta_{W1} \theta_{H1} \theta + (1-\theta_{F2}) \theta_{W2} \theta_{H2} (1-\theta)} \\ & + N_{cr0} \ \frac{\theta_{F1} \theta_{W1} (1- \theta_{H1}) - \theta_{F2} \theta_{W2} (1- \theta_{H2})}{\theta_{F1} \theta_{W1} (1- \theta_{H1}) \theta + \theta_{F2} \theta_{W2} (1- \theta_{H2}) (1-\theta)} \\ & + N_{lr0} \ \frac{(1- \theta_{F1}) \theta_{W1} (1- \theta_{H1}) - (1- \theta_{F2}) \theta_{W2} (1- \theta_{H2})}{(1- \theta_{F1}) \theta_{W1} (1- \theta_{H1}) \theta + (1- \theta_{F2}) \theta_{W2} (1- \theta_{H2}) (1-\theta)} \\ & + N_{cg1} \ \frac{\theta_{F1} (1- \theta_{W1}) \theta_{H1} - \theta_{F2} (1- \theta_{W2}) \theta_{H2}}{\theta_{F1} (1- \theta_{W1}) \theta_{H1} \theta + \theta_{F2} (1- \theta_{W2}) \theta_{H2} (1-\theta)} \\ & + N_{lg1} \ \frac{(1- \theta_{F1}) (1- \theta_{W1}) \theta_{H1} - (1- \theta_{F2}) (1- \theta_{W2}) \theta_{H2}}{(1- \theta_{F1}) (1- \theta_{W1}) \theta_{H1} \theta + (1- \theta_{F2}) (1- \theta_{W2}) \theta_{H2} (1-\theta)} \\ & + N_{cg0} \ \frac{\theta_{F1} (1- \theta_{W1}) (1- \theta_{H1}) - \theta_{F2} (1- \theta_{W2}) (1- \theta_{H2})}{\theta_{F1} (1- \theta_{W1}) (1- \theta_{H1}) \theta + \theta_{F2} (1- \theta_{W2}) (1- \theta_{H2}) (1-\theta)} \\ & + N_{lg0} \ \frac{(1- \theta_{F1}) (1- \theta_{W1}) (1- \theta_{H1}) - (1- \theta_{F2}) (1- \theta_{W2}) (1- \theta_{H2})}{(1- \theta_{F1}) (1- \theta_{W1}) (1- \theta_{H1}) \theta + (1- \theta_{F2}) (1- \theta_{W2}) (1- \theta_{H2}) (1-\theta)} \end{aligned}$$

By inspection, we can see that whenever $\theta_{F1}= \theta_{F2}$, $\theta_{W1}= \theta_{W2}$, and $\theta_{H1}= \theta_{H2}$, the derivative is identically zero. Moreover, each term in the above expression has the form $k/f(\theta)$ where $k$ does not contain $\theta$ and $f'(\theta)$ evaluates to zero under these conditions. Thus the second derivative ${\partial^2L}/{\partial\theta^2}$ is a collection of terms of the form $- k f'(\theta)/(f(\theta))^2$, all of which evaluate to zero. In fact, all derivatives evaluate to zero under these conditions, so the likelihood is completely flat with respect to $\theta$ in the subspace defined by $\theta_{F1}= \theta_{F2}$, $\theta_{W1}= \theta_{W2}$, and $\theta_{H1}= \theta_{H2}$. Another way to see this is to note that, in this subspace, the terms within the logs in the expression for $L(\mathbf{d})$ simplify to terms of the form $\phi_F \phi_W \phi_H \theta + \phi_F \phi_W \phi_H (1- \theta) = \phi_F \phi_W \phi_H$, so that the likelihood is in fact independent of $\theta$!

A representative partial derivative ${\partial L}/{\partial \theta_{F1}}$ is given by

$$\begin{aligned} & N_{cr1} \ \frac{\theta_{W1} \theta_{H1} \theta}{\theta_{F1} \theta_{W1} \theta_{H1} \theta + \theta_{F2} \theta_{W2} \theta_{H2} (1-\theta)} \\ & - N_{lr1} \ \frac{\theta_{W1} \theta_{H1} \theta}{(1-\theta_{F1}) \theta_{W1} \theta_{H1} \theta + (1-\theta_{F2}) \theta_{W2} \theta_{H2} (1-\theta)} \\ & + N_{cr0} \ \frac{\theta_{W1} (1- \theta_{H1}) \theta}{\theta_{F1} \theta_{W1} (1- \theta_{H1}) \theta + \theta_{F2} \theta_{W2} (1- \theta_{H2}) (1-\theta)} \\ & - N_{lr0} \ \frac{\theta_{W1} (1- \theta_{H1}) \theta}{(1- \theta_{F1}) \theta_{W1} (1- \theta_{H1}) \theta + (1- \theta_{F2}) \theta_{W2} (1- \theta_{H2}) (1-\theta)} \\ & + N_{cg1} \ \frac{(1- \theta_{W1}) \theta_{H1} \theta}{\theta_{F1} (1- \theta_{W1}) \theta_{H1} \theta + \theta_{F2} (1- \theta_{W2}) \theta_{H2} (1-\theta)} \\ & - N_{lg1} \ \frac{(1- \theta_{W1}) \theta_{H1} \theta}{(1- \theta_{F1}) (1- \theta_{W1}) \theta_{H1} \theta + (1- \theta_{F2}) (1- \theta_{W2}) \theta_{H2} (1-\theta)} \\ & + N_{cg0} \ \frac{(1- \theta_{W1}) (1- \theta_{H1}) \theta}{\theta_{F1} (1- \theta_{W1}) (1- \theta_{H1}) \theta + \theta_{F2} (1- \theta_{W2}) (1- \theta_{H2}) (1-\theta)} \\ & - N_{lg0} \ \frac{(1- \theta_{W1}) (1- \theta_{H1}) \theta}{(1- \theta_{F1}) (1- \theta_{W1}) (1- \theta_{H1}) \theta + (1- \theta_{F2}) (1- \theta_{W2}) (1- \theta_{H2}) (1-\theta)} \end{aligned}$$

Unlike the previous case, here the individual terms do not evaluate to zero. Writing $\theta_{F1}= \theta_{F2} = N_c/N$, etc., the expression for ${\partial L}/{\partial \theta_{F1}}$ becomes

$$\begin{aligned} & N_{cr1} \ \frac{N\,N_r N_1 \theta}{N_c N_r N_1 \theta + N_c N_r N_1 (1-\theta)} \\ & - N_{lr1} \ \frac{N\,N_r N_1 \theta}{(N-N_c) N_r N_1 \theta + (N-N_c) N_r N_1 (1-\theta)} \\ & + N_{cr0} \ \frac{N\,N_r (N- N_1) \theta}{N_c N_r (N- N_1) \theta + N_c N_r (N- N_1) (1-\theta)} \\ & - N_{lr0} \ \frac{N\,N_r (N- N_1) \theta}{(N- N_c) N_r (N- N_1) \theta + (N- N_c) N_r (N- N_1) (1-\theta)} \\ & + N_{cg1} \ \frac{N\,(N- N_r) N_1 \theta}{N_c (N- N_r) N_1 \theta + N_c (N- N_r) N_1 (1-\theta)} \\ & - N_{lg1} \ \frac{N\,(N- N_r) N_1 \theta}{(N- N_c) (N- N_r) N_1 \theta + (N- N_c) (N- N_r) N_1 (1-\theta)} \\ & + N_{cg0} \ \frac{N\,(N- N_r) (N- N_1) \theta}{N_c (N- N_r) (N- N_1) \theta + N_c (N- N_r) (N- N_1) (1-\theta)} \\ & - N_{lg0} \ \frac{N\,(N- N_r) (N- N_1) \theta}{(N- N_c) (N- N_r) (N- N_1) \theta + (N- N_c) (N- N_r) (N- N_1) (1-\theta)} \end{aligned}$$

This in turn simplifies to

$$\begin{aligned} \frac{\partial L}{\partial \theta_{F1}} &= \frac{(N_{cr1} + N_{cr0} + N_{cg1} + N_{cg0})N\theta}{N_c} - \frac{(N_{lr1} + N_{lr0} + N_{lg1} + N_{lg0})N\theta}{N - N_c} \\ &= \frac{N_c N\theta}{N_c} - \frac{(N-N_c) N\theta}{N- N_c} = 0\ . \end{aligned}$$

Thus, we have a stationary point as expected.

To identify the nature of the stationary point, we need to examine the second derivatives. We will not do this exhaustively, but will note that

$$\begin{aligned} {\partial^2 L}/{\partial \theta_{F1}^2} &= - N_{cr1} \ \frac{(\theta_{W1} \theta_{H1} \theta)^2}{(\theta_{F1} \theta_{W1} \theta_{H1} \theta + \theta_{F2} \theta_{W2} \theta_{H2} (1-\theta))^2} \\ & - N_{lr1} \ \frac{(\theta_{W1} \theta_{H1} \theta)^2}{((1-\theta_{F1}) \theta_{W1} \theta_{H1} \theta + (1-\theta_{F2}) \theta_{W2} \theta_{H2} (1-\theta))^2} \ldots \end{aligned}$$

with all terms negative, so that the likelihood is concave along each of these parameters taken alone. This does not make the stationary point a local maximum: a full analysis requires evaluating the Hessian matrix of second derivatives and calculating its eigenvalues. For these data, at $\theta = 0.6$, they are about $-2135$, $-2118$, $-2077$, $-527$, $-381$, $0$ (the flat direction $\theta$), and $+930$: moving the conditional parameters of the two bags apart, in the direction of the positive correlation between the attributes in the data, increases the likelihood, so the fixed point is a saddle point. EM nonetheless stays there, because its updates keep the two bags identical.
