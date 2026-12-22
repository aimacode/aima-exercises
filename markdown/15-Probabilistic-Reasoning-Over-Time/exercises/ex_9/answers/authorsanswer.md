The correct model is a DBN with location and heading variables along with a single atemporal variable for the policy $\Phi$ which has all the state variables as children. We can reduce the inference problem to computations on the three original models by summing out the policy variable as follows:

$$\begin{aligned} P(X_t\,|\, e_{1:t}) &= \sum_{\phi} P(X_t\,|\, e_{1:t},\phi) P(\phi\,|\, e_{1:t}) \\ &= \alpha \sum_{\phi} P(X_t\,|\, e_{1:t},\phi) P(e_{1:t}\,|\, \phi) P(\phi) \end{aligned}$$

Thus, we need to run both the filtering calculation and the likelihood calculation (as described in the text) for each of the three policies. The likelihood times the prior gives the posterior for the policy, and the state estimate is the posterior-weighted combination of the three state estimates.

Generally we expect the policy to be quickly recognizable in cases where it has a significant impact on the percepts; if the impact is small (as, for example, in the case of a small southeasterly bias) the inability to identify the policy will not have a large effect on accuracy.
