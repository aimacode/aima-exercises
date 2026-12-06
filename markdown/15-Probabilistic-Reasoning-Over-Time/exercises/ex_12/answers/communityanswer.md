Write $\mathbf{P}(\mathbf{X}_{t+1} \mid \mathbf{x}_t, S_t=i) = N(\mathbf{F}_i\mathbf{x}_t, \mathbf{\Sigma}_{x,i})(\mathbf{x}_{t+1})$ for the linear Gaussian transition model of mode $i$ and $\mathbf{P}(\mathbf{Z}_t \mid \mathbf{x}_t) = N(\mathbf{H}\mathbf{x}_t,\mathbf{\Sigma}_z)(\mathbf{z}_t)$ for the sensor model (the argument works equally if $\mathbf{H}$ and $\mathbf{\Sigma}_z$ depend on the mode).

**a.** Conditioning on the discrete state,

$$\mathbf{P}(\mathbf{x}_1) = \sum_{i=1}^{k} P(S_0=i)\int \mathbf{P}(\mathbf{x}_1 \mid \mathbf{x}_0, S_0=i)\,\mathbf{P}(\mathbf{x}_0)\,d\mathbf{x}_0 .$$

For each $i$ the integral is the ordinary Kalman prediction step: a linear Gaussian model applied to a Gaussian gives the Gaussian $N(\mathbf{F}_i\boldsymbol{\mu}_0, \mathbf{F}_i\mathbf{\Sigma}_0\mathbf{F}_i^\top+\mathbf{\Sigma}_{x,i})$. So $\mathbf{P}(\mathbf{X}_1)$ is a weighted sum of $k$ Gaussians with weights $P(S_0=i)$, which are nonnegative and sum to 1: a mixture of Gaussians.

**b.** Since $S_t$ is also hidden, the belief state is the joint distribution of $S_t$ and $\mathbf{X}_t$. Suppose it is a mixture of $m$ components, component $j$ having weight $w_j$, a distribution over $S_t$ and a Gaussian over $\mathbf{X}_t$ (if the components carry a definite current mode, as in the construction below, the distribution over $S_t$ is a point mass). Then

$$P(\mathbf{x}_{t+1}, S_{t+1} \mid \mathbf{e}_{1:t}) = \sum_{j=1}^m w_j \sum_{i=1}^k P(S_t=i \mid j)\, P(S_{t+1} \mid S_t=i) \int N(\mathbf{F}_i\mathbf{x}_t,\mathbf{\Sigma}_{x,i})(\mathbf{x}_{t+1})\, N_j(\mathbf{x}_t)\, d\mathbf{x}_t ,$$

and each pair $(j, i)$ gives a Gaussian over $\mathbf{x}_{t+1}$, as in (a): $km$ components. The update multiplies each component by the Gaussian likelihood $P(\mathbf{z}_{t+1} \mid \mathbf{x}_{t+1})$; as in the Kalman update, the product of two Gaussians in $\mathbf{x}_{t+1}$ is an unnormalized Gaussian, whose normalizing constant is the predicted likelihood of $\mathbf{z}_{t+1}$ under that component, $N(\mathbf{H}\boldsymbol{\mu}_{ji}, \mathbf{H}\mathbf{\Sigma}_{ji}\mathbf{H}^\top+\mathbf{\Sigma}_z)(\mathbf{z}_{t+1})$. After renormalizing, $\mathbf{P}(\mathbf{X}_{t+1} \mid \mathbf{e}_{1:t+1})$ is a mixture of $km$ Gaussians, with new weights proportional to the old weight times the mode transition probability times this likelihood. In general no two components coincide, so they cannot be merged, and by induction from (a) the filtered estimate at time $t$ has $k^t$ components.

**c.** Each component corresponds to one sequence of modes $s_0, s_1, \ldots, s_{t-1}$ (one history of maneuvers), and its weight is the posterior probability of that sequence given the evidence, $P(s_{0:t-1} \mid \mathbf{e}_{1:t})$; the Gaussian is the Kalman filter estimate of $\mathbf{X}_t$ that one would obtain if that sequence of modes were known. This is why practical switching Kalman filters keep only the most probable components, or merge components with the same recent history.
