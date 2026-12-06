This is the optimizer's curse. Model each car's estimated quality as $\hat q = q + \epsilon$, where the true quality $q$ varies from car to car with standard deviation $\tau$ and the estimation error $\epsilon$ is unbiased, independent, Gaussian with standard deviation $\sigma$. Both buyers choose the car with the highest estimate. Let $E_k$ be the expected maximum of $k$ independent standard normal variables; numerically $E_{5}\approx 1.16$ and $E_{11}\approx 1.59$.

**Who gets the better car.** Pat. The maximum of more estimates is larger, and when the cars really differ ($\tau>0$) a larger estimate means a larger expected true quality: with Gaussian priors $E[q \mid \hat q] = \frac{\tau^2}{\tau^2+\sigma^2}\hat q$ (measuring quality from the average), so the expected true quality of the chosen car is $\frac{\tau^2}{\sqrt{\tau^2+\sigma^2}}E_k$, which grows with $k$. Pat's car is better on average, though of course not in every instance.

**Who is more disappointed.** Also Pat. The chosen car is the one whose estimate is highest, so it is biased towards cars whose error is positive, and the expected disappointment (estimate minus true quality of the chosen car) is

$$E[\hat q - q \mid \text{chosen}] = \frac{\sigma^2}{\sqrt{\tau^2+\sigma^2}}E_k,$$

which also grows with $k$. In the extreme case where all cars are actually of the same quality ($\tau=0$), all the differences between the estimates are noise, and the disappointment is $E_k\,\sigma$: about $1.16\,\sigma$ for Chris, with five cars, and $1.59\,\sigma$ for Pat, with eleven cars. So Pat is more disappointed by about 0.42 standard deviations of the estimation error. When the cars do differ, both disappointments are scaled by $\sigma/\sqrt{\tau^2+\sigma^2}$ and the gap shrinks in proportion, but Pat remains the more disappointed one. (A Bayesian buyer who uses $E[q \mid \hat q]$ instead of $\hat q$ would not be disappointed on average, and would still choose the same car here, since all cars share the same prior.)

$E_k$ is computed as $\int x\,k\,\phi(x)\Phi(x)^{k-1}dx$, e.g., with `scipy.integrate.quad`.
