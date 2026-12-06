I use the event calculus of the chapter: events are objects with times, $Happens(e,i)$ says that event $e$ occupies interval $i$, and fluents hold at times through $T(f,t)$.

**The scenario.**

$$\begin{array}{l}
E_1 \in Buyings \land Buyer(E_1) = John \land Seller(E_1) = SF \land Location(E_1) = SF \land Happens(E_1, I_1) \land During(I_1, Yesterday) \\
SF \in Supermarkets \land SF \in SafewayStores \land In(SF, NorthBerkeley) \\
Item(E_1, T_s) \land T_s \subseteq Tomatoes \land Weight(BunchOf(T_s)) = Pounds(2) \\
Item(E_1, G) \land G \in GroundBeef \land Weight(G) = Pounds(1)
\end{array}$$

($T_s$ is the set of tomatoes bought; the tomatoes and the beef are the items of the purchase.)

**Background knowledge**, written generally and only as detailed as the questions require:

1. Category hierarchy: $GroundBeef \subset Beef \subset Meat \subset Food$, $Tomatoes \subset Vegetables \subset Food$; $SafewayStores \subset Supermarkets \subset Stores$; $Deodorant \subset Toiletries$.
2. Weights: a tomato weighs at most half a pound, $\forall\,x\;\, x \in Tomatoes \Rightarrow Weight(x) \leq Pounds(0.5)$; with additivity of weight, $Weight(BunchOf(s)) = Pounds(2)$ implies $|s| \geq 4$.
3. Buying: the buyer pays and owns the items afterwards, $\forall\,e,x,b\;\; e \in Buyings \land Buyer(e) = b \land Item(e,x) \land Happens(e,i) \Rightarrow T(Owns(b,x), End(i))$ and $T(Has(b,x),End(i))$, and ownership persists unless the object is consumed, sold or given away (persistence of fluents with nothing happening since yesterday that changes it).
4. Payment: $\forall\,e\;\; e \in Buyings \Rightarrow \exists\,m\;\, Payment(e,m) \land (m \in Money \lor m \in CreditCards)$, the means of payment is carried by the buyer to the place of the buying, $T(Carries(Buyer(e),m), Start(i)) \land Location(Buyer(e),Start(i)) = Location(e)$, and paying transfers money: $Funds(Buyer(e), End(i)) < Funds(Buyer(e), Start(i))$ (with a credit card, the debt increases, so the net funds still decrease).
5. Adults: people who do the grocery shopping in a supermarket are, by default, adults: $\forall\,e\;\; e \in Buyings \land Seller(e) \in Supermarkets \land Buyer(e) \in Persons \land \lnot Abnormal_1(e) \Rightarrow Buyer(e) \in Adults$.
6. Seeing: two people in the same small store doing the same thing at the same time, e.g., picking tomatoes from the same display, see each other (default): $Happens(e_1,i) \land Happens(e_2,i) \land Location(e_1) = Location(e_2) = s \land s \in Supermarkets \land SameSection(e_1,e_2) \Rightarrow Sees(Buyer(e_1), Buyer(e_2), i)$, where buying the same kind of produce implies the same section.
7. Origin of goods: tomatoes are grown on farms, $\forall\,x\;\, x \in Tomatoes \Rightarrow \exists\,f\;\, f \in Farms \land GrownAt(x,f)$, and supermarkets do not produce what they sell but buy it from suppliers: $s \in Supermarkets \land x \in Vegetables \Rightarrow \lnot MadeAt(x,s)$.
8. Use: food bought by a person in a supermarket is normally eaten by the buyer or the buyer's household, $Buyer(e) = b \land Item(e,x) \land x \in Food \Rightarrow \exists\,e'\;\, e' \in Eatings \land Eater(e') \in Household(b) \land Eaten(e') = x \land After(e',e)$.
9. What supermarkets sell: $\forall\,s\;\, s \in Supermarkets \Rightarrow \exists\,x\;\, x \in Food \land Sells(s,x)$, and likewise for $Toiletries$ and $Deodorant$; $Sells(s,c)$ for every category $c$ of the standard supermarket assortment (food, drinks, cleaning products, toiletries).

**Chains of reasoning.**

1. $E_1$ is a buying by John in a supermarket, so by 5 John is (by default) an adult.
2. By 3, John owns and has the tomatoes in $T_s$ from the end of $I_1$, and nothing is known to have happened since; by 2, $|T_s| \geq 4 \geq 2$. Yes (unless he has eaten them already, which the default persistence rules out).
3. $G \in GroundBeef \subset Meat$, so he bought an item in $Meat$. Yes.
4. Mary buying tomatoes at the same time means an event $E_2 \in Buyings$ with $Buyer(E_2) = Mary$, $Location(E_2) = SF$, $Happens(E_2, I_1)$ and tomato items; the same kind of produce puts them in the same section, so by 6 John saw her (by default).
5. By 7, tomatoes are grown on farms and $SF$ is a supermarket, so they are not made there. No.
6. By 8 they will be eaten by John or his household. Eat them.
7. $SF \in SafewayStores \subset Supermarkets$, and by 9 supermarkets sell deodorant. Yes.
8. By 4 the buying had a payment $m$, money or a credit card, which John carried to the supermarket. Yes.
9. By 4 his funds after the purchase are lower than before. Yes.

Several of these conclusions (1, 2, 4, 6) are defaults that ordinary logic cannot retract, e.g., a child might do the shopping, or the tomatoes might be a gift; a faithful system would use a nonmonotonic logic such as default logic or circumscription, as discussed at the end of the chapter, with the normal cases marked by abnormality predicates such as $Abnormal_1$ in 5.
