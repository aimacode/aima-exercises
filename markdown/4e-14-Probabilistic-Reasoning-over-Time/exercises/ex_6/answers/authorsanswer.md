**a.** For this modified HMM, we have the dynamics and observation update in a single update because one of the usual independence assumptions no longer holds.

$$\begin{aligned} P(x_t|s_{1:t}, g_{1:t}) &\!= \sum_{x_{t-1}} P(x_{t-1}, x_t|s_t, g_t, s_{1:t-1}, g_{1:t-1}) \\ &\!= \dfrac{1}{P(s_t, g_t|s_{1:t-1}, g_{1:t-1})} \sum_{x_{t-1}} P(x_{t-1}, x_t, s_t, g_t|s_{1:t-1}, g_{1:t-1}) \\ &\!= \dfrac{1}{P(s_t, g_t|s_{1:t-1}, g_{1:t-1})} \sum_{x_{t-1}} P(s_t, g_t|x_{t-1}, x_t, s_{1:t-1}, g_{1:t-1})\\ &\qquad P(x_{t-1}, x_t|s_{1:t-1}, g_{1:t-1}) \\ &\!= \dfrac{1}{P(s_t, g_t|s_{1:t-1}, g_{1:t-1})} \sum_{x_{t-1}} P(s_t, g_t|x_{t-1}, x_t) P(x_t|x_{t-1}, s_{1:t-1}, g_{1:t-1})\\ &\qquad P(x_{t-1}|s_{1:t-1}, g_{1:t-1}) \\ &\!= \dfrac{1}{P(s_t, g_t|s_{1:t-1}, g_{1:t-1})} \sum_{x_{t-1}} P(s_t|x_{t-1}, x_t) P(g_t|x_{t-1}, x_t) P(x_t|x_{t-1})\\ &\qquad P(x_{t-1}|s_{1:t-1}, g_{1:t-1}) \\ &\!= \dfrac{1}{P(s_t, g_t|s_{1:t-1}, g_{1:t-1})} \sum_{x_{t-1}} P(s_t|x_{t-1}, x_t) P(g_t|x_t) P(x_t|x_{t-1})\\ &\qquad P(x_{t-1}|s_{1:t-1}, g_{1:t-1}) \\ \end{aligned}$$

In the third to last step, we use the independence assumption $S_t, G_t \perp\!\!\!\perp S_{1:t-1}, G_{1:t-1} | X_{t-1}, X_t$; in the second to last step, we use the independence assumption $S_t \perp\!\!\!\perp G_t | X_{t-1}, X_t$ and $X_t \perp\!\!\!\perp S_{1:t-1}, G_{1:t-1} | X_{t-1}$; and in the last step, we use the independence assumption $G_t \perp\!\!\!\perp X_{t-1} | X_t$.

**b.** If we remove the summation from the forward update equation of part (a), we get a joint probability of the states,

$$P(x_{1:t}|s_{1:t}, g_{1:t}) = \dfrac{P(s_t|x_{t-1}, x_t) P(g_t|x_t) P(x_t|x_{t-1})}{P(s_t, g_t|s_{1:t-1}, g_{1:t-1})} P(x_{1:t-1}|s_{1:t-1}, g_{1:t-1}).$$

We can define $m_t[x_t]$ to be the maximum joint probability of the states (for a particular $x_t$) given all past and current observations, times some constant, and then we can find a recursive relationship for $m_t[x_t]$,

$$\begin{aligned} m_t[x_t] &\!= P(s_{1:t}, g_{1:t}) \max_{x_{1:t-1}} P(x_{1:t}|s_{1:t}, g_{1:t}) \\ &\!= P(s_{1:t}, g_{1:t}) \max_{x_{1:t-1}} \dfrac{P(s_t|x_{t-1}, x_t) P(g_t|x_t) P(x_t|x_{t-1})}{P(s_t, g_t|s_{1:t-1}, g_{1:t-1})} P(x_{1:t-1}|s_{1:t-1}, g_{1:t-1}) \\ &\!= \max_{x_{t-1}} P(s_t|x_{t-1}, x_t) P(g_t|x_t) P(x_t|x_{t-1}) \dfrac{P(s_{1:t}, g_{1:t})}{P(s_t, g_t|s_{1:t-1}, g_{1:t-1})}\\ & \qquad \max_{x_{1:t-2}} P(x_{1:t-1}|s_{1:t-1}, g_{1:t-1}) \\ &\!= \max_{x_{t-1}} P(s_t|x_{t-1}, x_t) P(g_t|x_t) P(x_t|x_{t-1}) P(s_{1:t-1}, g_{1:t-1}) \\ & \qquad \max_{x_{1:t-2}} P(x_{1:t-1}|s_{1:t-1}, g_{1:t-1}) \\ &\!= \max_{x_{t-1}} P(s_t|x_{t-1}, x_t) P(g_t|x_t) P(x_t|x_{t-1}) m_{t-1}[x_{t-1}]. \end{aligned}$$

Notice that the maximum joint probability of states up to time $t=T$ given all past and current observations is given by

$$\max_{x_{1:T}} P(x_{1:T}|s_{1:T}, g_{1:T}) = \dfrac{\max_{x_T} m_T[x_T]}{P(s_{1:T}, g_{1:T})}.$$

We can recover the actual most likely sequence of states by keeping back pointers to the states that maximized the Viterbi update equations.
