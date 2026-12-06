A determination $P(x,z) \succ Q(x,w)$ says that any two objects that agree on $P$ agree on $Q$:

$$\forall x, y, z, w\ \ P(x,z) \wedge P(y,z) \wedge Q(x,w) \Rightarrow Q(y,w)\ .$$

**a.** $Design(c,d) \wedge Denomination(c,n) \succ Mass(c,m)$:

$$\forall c_1, c_2, d, n, m\ \ Design(c_1,d) \wedge Design(c_2,d) \wedge Denomination(c_1,n) \wedge Denomination(c_2,n) \wedge Mass(c_1,m) \Rightarrow Mass(c_2,m)\ .$$

True up to small tolerances: a mint produces each coin type to a fixed specification of metal, diameter and thickness. (Design alone would almost suffice; the denomination distinguishes coins of different value that share a design, as in some series.) It fails for worn, damaged or counterfeit coins, so in practice it holds for masses measured to a coarse precision.

**b.** For a fixed program $p$, $Input(p,x,i) \succ Output(p,x,o)$, where $x$ ranges over runs of $p$:

$$\forall x_1, x_2, i, o\ \ Input(p,x_1,i) \wedge Input(p,x_2,i) \wedge Output(p,x_1,o) \Rightarrow Output(p,x_2,o)\ .$$

True for a deterministic program, provided "input" means everything the program reads: arguments, files, the clock, the environment, random-number seeds, and so on. It is false for programs whose behavior depends on unrecorded sources (thread scheduling, true random numbers, uninitialized memory), and of course a run may also fail to terminate or crash for reasons outside the program (out of memory).

**c.** $Climate(x,c) \wedge Diet(x,f) \wedge Exercise(x,e) \wedge Metabolism(x,m) \succ WeightChange(x,g)$:

$$\forall x, y, c, f, e, m, g\ \ Climate(x,c) \wedge Climate(y,c) \wedge Diet(x,f) \wedge Diet(y,f) \wedge Exercise(x,e) \wedge Exercise(y,e) \wedge Metabolism(x,m) \wedge Metabolism(y,m) \wedge WeightChange(x,g) \Rightarrow WeightChange(y,g)\ .$$

Approximately true, by energy balance: weight change is energy intake minus expenditure, intake is given by the food, and expenditure by basal metabolism, exercise and the energy spent on thermoregulation (climate). It holds only if the terms are read broadly: "metabolism" must include body size and composition, digestion efficiency and hormonal state, and short-term changes in water retention are not accounted for. As a determination over vaguely measured quantities it is a good approximation, not a law.

**d.** $Bald(MaternalGrandfather(x)) \succ Bald(x)$; since both sides are Boolean, this can be written

$$\forall x, y\ \ \big(Bald(MaternalGrandfather(x)) \Leftrightarrow Bald(MaternalGrandfather(y))\big) \Rightarrow \big(Bald(x) \Leftrightarrow Bald(y)\big)\ .$$

False. The idea comes from the androgen-receptor gene, which is on the X chromosome: a man gets his X from his mother, and she got one of her two X chromosomes from her father. But the mother passes her father's X only with probability $1/2$, male-pattern baldness also depends on several genes on other chromosomes (some inherited from the father), age and hormones matter, and women rarely go bald whatever their grandfather looked like. So two people whose maternal grandfathers are both bald can differ in baldness; the grandfather's baldness is evidence, not a determining factor.
