**a.** With a category for each model and year, and the function $\mathit{Value}(c)$ for the value of a car, three of the 11,000 sentences are

$$
\begin{aligned}
&\forall\,c\ \ c \in \mathit{DodgeVans1973} \Rightarrow \mathit{Value}(c) = \$575,\\
&\forall\,c\ \ c \in \mathit{FordMustangs1965} \Rightarrow \mathit{Value}(c) = \$1500,\\
&\forall\,c\ \ c \in \mathit{VolkswagenBeetles1970} \Rightarrow \mathit{Value}(c) = \$900
\end{aligned}
$$

(the last two values are made up). To find the value of a particular car, say $\mathit{MyVan}$ with $\mathit{MyVan} \in \mathit{DodgeVans1973}$, one asks the backward chainer $\mathit{Value}(\mathit{MyVan}) = v$; the goal unifies with the head of every one of the 11,000 rules, and for each of them the prover tries to prove $\mathit{MyVan} \in \mathit{Category}_i$, which fails for all but one.

**b.** Backward chaining, therefore, takes time linear in the number of models (11,000 attempts in the worst case, each of which may itself require chaining through subcategory links), because the rules are indexed by their head, $\mathit{Value}$, which is the same for all of them. The inheritance method of semantic networks follows the $\mathit{MemberOf}$ link from the node of the car to its category and reads the value attached there, which takes constant time (or time proportional to the depth of the hierarchy, if the value is inherited from a supercategory).

**c.** In forward chaining the rules are triggered by their premises. When $\mathit{MyVan} \in \mathit{DodgeVans1973}$ is added to the knowledge base, indexing on the predicate and on the category constant retrieves only the one rule whose premise mentions $\mathit{DodgeVans1973}$, which fires and adds $\mathit{Value}(\mathit{MyVan}) = \$575$. The work per car is constant, and with only the 11,000 rules about prices in the knowledge base nothing else is triggered.

**d.** Neither method works well if the membership of a car in its category is not stated directly but has to be derived, e.g., if the car is described by its attributes ($\mathit{Make}(c, \mathit{Dodge})$, $\mathit{Year}(c, 1973)$, $\mathit{BodyType}(c, \mathit{Van})$) and the rules are written as $\mathit{Make}(c, \mathit{Dodge}) \land \mathit{Year}(c, 1973) \land \mathit{BodyType}(c, \mathit{Van}) \Rightarrow \mathit{Value}(c) = \$575$: backward chaining still tries all the rules, and forward chaining, triggered by $\mathit{Make}(c, \mathit{Dodge})$, makes partial matches with every rule about Dodges of every year and type (and when there are many cars in the knowledge base, forward chaining computes the value of all of them, even if only one is asked for).

**e.** Using the hint, the value depends only on the model and the year, so it should be represented as a function of them rather than as 11,000 rules: one general rule

$$
\forall\,c\ \ \mathit{Value}(c) = \mathit{BlueBook}(\mathit{Model}(c), \mathit{Year}(c)),
$$

and 11,000 ground facts such as $\mathit{BlueBook}(\mathit{DodgeVan}, 1973) = \$575$. A query then uses the one rule, derives (or reads) the model and the year of the car, and retrieves a single fact by indexing on its arguments (e.g., by hashing), in constant time with either forward or backward chaining, whatever the number of models.
