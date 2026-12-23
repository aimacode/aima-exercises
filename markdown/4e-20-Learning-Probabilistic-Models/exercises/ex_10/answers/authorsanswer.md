**a.** We gather the following probabilities from the definitions in the problem:

- identical male twins: $\theta p$
- identical female twins: $\theta (1-p)$
- fraternal male twin: $(1- \theta) q^2$
- fraternal female twins: $(1-\theta) (1-q)^2$
- fraternal opposite gender twins: $(1-\theta) \cdot 2q(1-q)$.

Therefore, the likelihood is

$$\begin{aligned} L(\theta, p,q) &= (\theta p)^{m_i} (\theta (1-p)) ^{f_i} ((1-\theta) q^2)^{m_f} ((1-\theta)(1-q)^2)^{f_f} ((1-\theta) 2q(1-q))^{b} \\ &= \theta ^ {(m_i + f_i)} (1-\theta)^{(m_f+f_f+b)} p^{m_i} (1-p)^{f_i} q^{2m_f} (1-q)^{2f_f} (2q(1-q))^b \end{aligned}$$

**b.** To get the maximum likelihood estimate, we have to maximize the log likelihood $l = \log L(\theta,p,q)$ by taking partial derivatives:

$$\begin{aligned} & \frac{\partial l}{ \partial \theta} = \frac{m_i+f_i}{\theta} - \frac{m_f+f_f+b}{1-\theta} =0 & \qquad & \theta_{\rm ML} = \frac{m_i + f_i }{m_i +f_i +m_f +f_f +b} \\ & \frac{\partial l}{ \partial p} = \frac{m_i}{p} - \frac{f_i}{1-p} =0 & \qquad & p_{\rm ML} = \frac{m_i }{m_i+f_i} \\ & \frac{\partial l}{\partial q} = \frac{2 m_f+b}{q} - \frac{2f_f +b}{1-q} = 0 & \qquad & q_{\rm ML} = \frac{2m_f+b }{2m_f+2f_f+2b} \end{aligned}$$
