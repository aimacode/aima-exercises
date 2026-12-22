Here is a simple version of the answer; it can be elaborated *ad infinitum*. Let the term $Buy(b,x,s,p)$ denote the event category of buyer $b$ buying object $x$ from seller $s$ for price $p$. We want to say about it that $b$ transfers the money to $s$, and $s$ transfers ownership of $x$ to $b$.

$$\begin{array}{lll} T(Buy(b,x,s,p),i) \Leftrightarrow \\ \qquad T(Owns(s,x),Start(i)) \land \\ \qquad \exists\,m\; Money(m) \land p = Value(m) \land T(Owns(b,m),Start(i)) \land \\ \qquad T(Owns(b,x),End(i)) \land T(Owns(s,m),End(i)) \end{array}$$
