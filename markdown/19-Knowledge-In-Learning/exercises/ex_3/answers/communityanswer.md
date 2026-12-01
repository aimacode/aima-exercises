Each determination $P \succ Q$ is written, as in section 19.4, as the first-order sentence saying that two objects that agree on $P$ agree on $Q$.

**a.** $ZipCode(x,z) \succ State(x,s)$, i.e.,

$$ZipCode(x,z)\wedge ZipCode(y,z)\wedge State(x,s) \Rightarrow State(y,s)\ ,$$

for addresses $x$ and $y$ in the U.S. It holds (almost) because of how ZIP codes are assigned: the first digit identifies a group of states and the first three digits a sectional center inside one state, i.e., a code is (in principle) a subdivision of a single state. It is not strictly true, since codes are assigned to delivery areas and a handful of them straddle a state line, e.g., 42223, the code of the Fort Campbell army base, which lies across the Kentucky–Tennessee border. For those the determination fails, and a learner that relies on it would mislabel the corresponding addresses.

**b.** $Design(x,d)\wedge Denomination(x,v) \succ Mass(x,m)$, i.e.,

$$Design(x,d)\wedge Denomination(x,v)\wedge Design(y,d)\wedge Denomination(y,v)\wedge Mass(x,m) \Rightarrow Mass(y,m)\ ,$$

for coins $x$ and $y$. It holds to the extent that the specification of a coin (which the mint fixes for each design and denomination) includes the metal and the dimensions, and that mass is understood up to the tolerance of the minting and the wear of circulation. It fails when the composition changes while the design stays the same: the U.S. cent kept its design in 1982 when its alloy changed from mostly copper to copper-plated zinc, and its mass dropped from about 3.1 to 2.5 grams. With "design" read as including the alloy (or with the year added to the left-hand side), the determination is true.

**c.** $Climate(x,c)\wedge FoodIntake(x,f)\wedge Exercise(x,e)\wedge Metabolism(x,r) \succ WeightChange(x,w)$, i.e.,

$$Climate(x,c)\wedge FoodIntake(x,f)\wedge Exercise(x,e)\wedge Metabolism(x,r)\wedge Climate(y,c)\wedge FoodIntake(y,f)\wedge Exercise(y,e)\wedge Metabolism(y,r)\wedge WeightChange(x,w) \Rightarrow WeightChange(y,w)\ ,$$

for persons $x$ and $y$ over the same period. It is (approximately) true by the conservation of energy: the change of body mass is determined by the energy taken in (food intake) minus the energy spent, which is the sum of the basal expenditure (metabolism), the activity (exercise) and the thermoregulation (climate). It holds only if each predicate is read broadly, e.g., food intake as the energy actually absorbed, and metabolism as including the effects of age, body size and hormones. Short-term changes of weight due to water retention, or to illness, are not covered, and therefore the determination is best seen as a strong regularity over weeks rather than a law over days.

**d.** $Bald(MaternalGrandfather(x)) \succ Bald(x)$, i.e.,

$$\left(Bald(MaternalGrandfather(x)) \Leftrightarrow Bald(MaternalGrandfather(y))\right) \Rightarrow \left(Bald(x) \Leftrightarrow Bald(y)\right)\ .$$

This determination is false. It comes from the observation that a gene associated with male-pattern baldness is on the X chromosome, which a man inherits from his mother and which she may have inherited from her father. However, the mother may also have passed on the X chromosome of her own mother, baldness depends on many other genes (and on age and hormones), and two brothers, who share the maternal grandfather, can differ in baldness, which is a direct counterexample (as are women, whose baldness is much rarer whatever their grandfather). At most it is a weak probabilistic dependence, of the kind defined in Exercise 19.4.
