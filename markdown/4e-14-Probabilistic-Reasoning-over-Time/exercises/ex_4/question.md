

Consider an HMM with state variables $\{X_i\}$ and emission variables $\{Y_i\}$.<br>

[<i>true</i> or <i>false</i>] $X_i$ is always conditionally independent of $Y_{i+1}$ given $X_{i+1}$.<br>

[<i>true</i> or <i>false</i>] There exists an HMM where $X_i$ is conditionally independent of $Y_i$ given $X_{i+1}$.<br>

[<i>true</i> or <i>false</i>] If $Y_i = X_i$ with probability $1$, and the state space is of size $k$, then the most efficient algorithm for computing $p(X_t | y_1 \cdots, y_t)$ takes $O(k)$ or less time.
