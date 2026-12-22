1.  $$\begin{aligned} L(\theta) &= P(X=4) P(X=2) P(X=7) P(X=9) \\ &= (1-\theta)^3 \theta (1-\theta)^1 \theta (1-\theta)^6 \theta (1-\theta)^8 \theta \\ &= (1-\theta)^{18} \theta^4 \end{aligned}$$

    $$\log L(\theta) = 18 \log (1-\theta) + 4 \log \theta$$

2.  We take a derivative of the log likelihood equation to find the MLE for theta, $\theta^{\rm ML}$:

    - At the maximum we have: $\frac{\partial \log L(\theta)}{\partial \theta} = 18 (\frac{-1}{1-\theta}) + 4 \frac{1}{\theta} = 0$.
    - After multiplying both sides by $(1-\theta)\theta$, $-18 \theta + 4 (1-\theta) = 0$ and hence we have an extremum at $\theta = \frac{4}{22} = \frac{2}{11}$.
    - Also: $\frac{\partial^2 \log L(\theta)}{\partial \theta ^2} = \frac{-18}{(1-\theta)^2} - \frac{4}{\theta^2} \lt 0$, hence the extremum is indeed a maximum, and hence $\theta^{\rm ML} = \frac{2}{11}$.
