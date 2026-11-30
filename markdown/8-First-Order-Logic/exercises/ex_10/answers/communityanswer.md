The codes are those of the question: (1) correct, (2) syntactically invalid, (3) valid but with the wrong meaning. ($\mathit{Border}$ and $\mathit{Borders}$ are taken to be the same predicate.)

**1. Paris and Marseilles are both in France.**

1. (2): $\land$ connects sentences, not terms, so $\mathit{Paris} \land \mathit{Marseilles}$ is not a term.
2. (1).
3. (3): it is true if only one of the two cities is in France.

**2. There is a country that borders both Iraq and Pakistan.**

1. (1).
2. (3): an existential with $\Rightarrow$ is true as soon as some object is not a country, whatever borders what.
3. (2): the scope of $\exists c$ ends at $\mathit{Country}(c)$, so $c$ is free in the consequent and the formula is not a sentence. (If free variables were read as universally quantified it would be (3).)
4. (2): $\mathit{Country}(c)$ is a sentence used as a term, and so is $\mathit{Iraq} \land \mathit{Pakistan}$.

**3. All countries that border Ecuador are in South America.**

1. (1).
2. (1): it is equivalent to the first, since $A \Rightarrow (B \Rightarrow C) \equiv (A \land B) \Rightarrow C$.
3. (3): for any $c$ that is not a country the antecedent is true, so it says that every non-country is in South America.
4. (3): it says that every object is a country that borders Ecuador and is in South America.

**4. No region in South America borders any region in Europe.**

1. (1).
2. (1), reading the extra closing bracket as a typo; without that it is syntactically invalid.
3. (3): it is equivalent to $\exists c \ \mathit{In}(c, \mathit{SouthAmerica}) \land \forall d \ (\mathit{In}(d, \mathit{Europe}) \Rightarrow \mathit{Borders}(c, d))$, i.e., some South American region borders every European region.
4. (1).

**5. No two adjacent countries have the same map color.**

1. (1), assuming no country borders itself (otherwise the sentence is false for $x = y$, and only the second version is right).
2. (1).
3. (3): it says that any two objects are countries that border each other and have different colors.
4. (2): $x \neq y$ is a sentence and cannot be the argument of the function $\mathit{MapColor}$.
