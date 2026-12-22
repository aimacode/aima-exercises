Stationarity requires the agent to have identical preferences between the sequence pair $[s_0,s_1,s_2,\ldots],\ [s_0,s'_1,s'_2,\ldots]$ and between the sequence pair $[s_1,s_2,\ldots],\ [s'_1,s'_2,\ldots]$. If the utility of a sequence is its maximum reward, we can easily violate stationarity. For example,

$$[4,3,0,0,0,\ldots] \sim [4,0,0,0,0,\ldots]$$

but

$$[3,0,0,0,\ldots] \succ [0,0,0,0,\ldots]\ .$$

We can still define $U^{\pi}(s)$ as the expected maximum reward obtained by executing $\pi$ starting in $s$. The agent's preferences seem peculiar, nonetheless. For example, if the current state $s$ has reward $R_{\max}$, the agent will be indifferent among all actions, but once the action is executed and the agent is no longer in $s$, it will suddenly start to care about what happens next.
