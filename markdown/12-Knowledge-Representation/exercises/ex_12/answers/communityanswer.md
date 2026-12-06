I use the measures of the chapter: $Pounds(w)$ is a weight, $\$(d)$ an amount of money, and $Weight(x)$ the weight of object $x$; the function $PerPound(c,st,t)$ gives the price per pound of the category $c$ (e.g., $Tomatoes$) in store $st$ at time $t$, written as a number of dollars.

**Individual objects.**

$$\forall\,x,c,st,t,r,w\;\; x \in c \land PerPound(c,st,t) = r \land Weight(x) = Pounds(w) \Rightarrow Price(x,st,t) = \$(r \times w)$$

For example, from $T_1 \in Tomatoes$, $PerPound(Tomatoes,Safeway,Now) = 1.50$ and $Weight(T_1) = Pounds(0.4)$ one obtains $Price(T_1,Safeway,Now) = \$(0.60)$. (Real stores round to the cent, which one could add with a $Round$ function.)

**A bag of tomatoes.** A bag of tomatoes is the object $BunchOf(s)$ for a set $s$ of tomatoes (the paper bag itself is not charged). Its weight is the sum of the weights of its members, defined recursively:

$$Weight(BunchOf(\{\})) = Pounds(0)$$

$$\forall\,x,s\;\; x \notin s \Rightarrow Weight(BunchOf(\{x\} \cup s)) = Weight(x) + Weight(BunchOf(s))$$

and it is priced by weight like a single tomato, since all its members are in the same category:

$$\forall\,s,c,st,t,r,w\;\; (\forall\,x\;\, x \in s \Rightarrow x \in c) \land PerPound(c,st,t) = r \land Weight(BunchOf(s)) = Pounds(w) \Rightarrow Price(BunchOf(s),st,t) = \$(r \times w)$$

Equivalently, since price is linear in weight, the price of the bag is the sum of the prices of its tomatoes. Addition of weights is defined by $Pounds(a) + Pounds(b) = Pounds(a+b)$.
