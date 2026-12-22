Let $Trade(b,x,a,y)$ denote the class of events where person $b$ trades object $y$ to person $a$ for object $x$:

$$\begin{array}{lll} T(Trade(b,x,a,y),i) \Leftrightarrow \\ \qquad T(Owns(b,y),Start(i)) \land T(Owns(a,x),Start(i)) \land \\ \qquad T(Owns(b,x),End(i)) \land T(Owns(a,y),End(i)) \end{array}$$

Now the only tricky part about defining buying in terms of trading is in distinguishing a price (a measurement) from an actual collection of money.

$$\begin{array}{lll} T(Buy(b,x,a,p),i) \Leftrightarrow \exists\,m\; Money(m)\land T(Trade(b,x,a,m),i) \land Value(m)= p \end{array}$$
