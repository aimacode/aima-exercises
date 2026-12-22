For an instance $i$ of a substance $s$ with price per pound $c$ and weight $n$ pounds, the price of $i$ will be $n \times c$, or in other words:

$$\begin{array}{lll} \forall\,i,s,n,c\; i \in s \land PricePer(s,Pounds(1)) = \$(c) 	\land Weight(i) = Pounds(n) \\ \qquad \Rightarrow Price(i) = \$(n \times c) \end{array}$$

If $b$ is the set of tomatoes in a bag, then $BunchOf(b)$ is the composite object consisting of all the tomatoes in the bag. Then we have

$$\begin{array}{lll} \forall\,b,s,n,c\; b \subset s \land PricePer(s,Pounds(1)) = \$(c)\\ 	\qquad\qquad{}\land Weight(BunchOf(b)) = Pounds(n) \\ \qquad \Rightarrow Price(BunchOf(b)) = \$(n \times c) \end{array}$$
