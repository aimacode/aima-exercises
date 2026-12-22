We'll trace through each iteration of the **while** loop in AC-3 (for one possible ordering of the arcs):

1.  Remove $SA-WA$, delete $G$ from $SA$.

2.  Remove $SA-V$, delete $R$ from $SA$, leaving only $B$.

3.  Remove $NT-WA$, delete $G$ from $NT$.

4.  Remove $NT-SA$, delete $B$ from $NT$, leaving only $R$.

5.  Remove $NSW-SA$, delete $B$ from $NSW$.

6.  Remove $NSW-V$, delete $R$ from $NSW$, leaving only $G$.

7.  Remove $Q-NT$, delete $R$ from $Q$.

8.  Remove $Q-SA$, delete $B$ from $Q$.

9.  Remove $Q-NSW$, delete $G$ from $Q$, leaving no domain for $Q$.
