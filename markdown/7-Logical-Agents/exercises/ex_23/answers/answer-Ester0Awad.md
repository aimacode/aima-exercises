---
Name: Esther Abdel Shahid
---
This sentence is actually valid (a tautology), meaning it evaluates to true under all possible truth
assignments for Food, Drinks, and Party. For part 1, if you construct a truth table with all 8
combinations of true and false for the three variables, you will find that the main conditional
operator comes out true every single time. To see why intuitively: the left side says that at least one
item (either Food or Drinks) guarantees a Party. The right side says having both Food and Drinks
guarantees a Party. Since having both means you definitely have at least one of them, the premise
always guarantees the conclusion, making the whole implication valid.
For parts 2 and 3, converting both sides to CNF and applying resolution directly confirms validity.
On the left side, (FoodParty)(DrinksParty)] simplifies using implication elimination (not A or B) and
associativity to a single CNF clause: (¬𝐹𝑜𝑜𝑑 ∨ ¬𝐷𝑟𝑖𝑛𝑘𝑠 ∨ 𝑃𝑎𝑟𝑡𝑦). On the right side,
[(𝐹𝑜𝑜𝑑 ∧ 𝐷𝑟𝑖𝑛𝑘𝑠) ⇒ 𝑃𝑎𝑟𝑡𝑦] converts by eliminating implication to
¬(𝐹𝑜𝑜𝑑 ∧ 𝐷𝑟𝑖𝑛𝑘𝑠) ∨ 𝑃𝑎𝑟𝑡𝑦, and applying De Morgan's law yields the exact same clause:
(¬𝐹𝑜𝑜𝑑 ∨ ¬𝐷𝑟𝑖𝑛𝑘𝑠 ∨ 𝑃𝑎𝑟𝑡𝑦). Because both sides are logically equivalent clauses, the full
sentence simplifies to c->, which is not C or C a standard tautology that always holds true. If you
run a proof by contradiction using resolution, you negate the whole statement, which turns the left
side into (not food and not drinks and party) and the negated right side into three unit clauses: Food,
Drinks, and not Party Resolving these unit clauses one by one against the main clause quickly derives
the empty clause, proving the original sentence is valid.
