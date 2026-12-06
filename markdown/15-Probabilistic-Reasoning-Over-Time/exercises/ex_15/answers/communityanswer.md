The DBN has one state variable per slice, $EnoughSleep_t$ (written $S_t$), with $S_{t-1}$ as its only parent, and two evidence variables, $RedEyes_t$ ($R_t$) and $SleepInClass_t$ ($C_t$), each with $S_t$ as its only parent; hence, the two observations are conditionally independent given the state. The prior refers to slice 0, before any observation, and the tables are

| $P(s_0)$ |
|---|
| 0.7 |

| $S_{t-1}$ | $P(s_t \mid S_{t-1})$ |
|---|---|
| $true$ | 0.8 |
| $false$ | 0.3 |

| $S_t$ | $P(r_t \mid S_t)$ | $P(c_t \mid S_t)$ |
|---|---|---|
| $true$ | 0.2 | 0.1 |
| $false$ | 0.7 | 0.3 |

For the HMM the two evidence variables are merged into a single variable $E_t = (R_t, C_t)$ with four values, whose sensor model is the product of the last two columns above (by the conditional independence of $R_t$ and $C_t$ given $S_t$). With the states ordered as $(true, false)$ and the observations as $(r, c), (r, \lnot c), (\lnot r, c), (\lnot r, \lnot c)$, the model is

$$\mathbf{P}(S_0) = \langle 0.7, 0.3\rangle\ ,\qquad
\mathbf{T} = \begin{pmatrix} 0.8 & 0.2 \\ 0.3 & 0.7 \end{pmatrix}\ ,\qquad
\mathbf{O} = \begin{pmatrix} 0.02 & 0.18 & 0.08 & 0.72 \\ 0.21 & 0.49 & 0.09 & 0.21 \end{pmatrix}\ ,$$

where $\mathbf{T}_{ij} = P(S_t = j \mid S_{t-1} = i)$ and $\mathbf{O}_{ik} = P(E_t = k \mid S_t = i)$, each row of $\mathbf{O}$ summing to 1 (e.g., $P(r, \lnot c \mid \lnot s) = 0.7 \cdot 0.7 = 0.49$); the diagonal matrix $\mathbf{O}_t$ of the matrix form of the forward algorithm holds the column of $\mathbf{O}$ of the observation at time $t$.
