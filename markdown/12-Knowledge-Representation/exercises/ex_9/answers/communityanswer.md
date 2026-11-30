I follow the chapter: $Water$, $Perrier$ and $Alcohol$ are substance categories, a piece of stuff $b$ is a member of them ($b \in Water$), temperatures and volumes are measures ($Centigrade(x)$, $Liters(x)$), and time-varying properties are fluents used with $T(f,t)$.

1. $\forall\,b,t\;\; b \in Water \land Centigrade(0) < Temperature(b,t) < Centigrade(100) \Rightarrow T(Liquid(b),t)$
2. $BoilingPoint(Water) = Centigrade(100)$, with the general meaning of boiling point, $\forall\,c,b,t\;\; b \in c \land Temperature(b,t) = BoilingPoint(c) \Rightarrow T(Boiling(b),t)$ (both 1 and 2 hold at standard pressure, which one could add as a further condition).
3. Let $B$ be John's water bottle, $B \in WaterBottles \land Owns(John,B)$; then $\forall\,w\;\; w \in Water \land T(Inside(w,B),Now) \Rightarrow T(Frozen(w),Now)$, where $T(Frozen(w),t) \Leftrightarrow T(Solid(w),t)$ for water.
4. $Perrier \subset Water$
5. $\exists\,p\;\; p \in Perrier \land T(Inside(p,B),Now)$. Together with 3 and 4 this entails that the Perrier in John's bottle is frozen.
6. $\forall\,c\;\; c \subseteq Substances \land \big(\exists\,b,t\;\, b \in c \land T(Liquid(b),t)\big) \Rightarrow \exists\,x\;\, FreezingPoint(c) = x$, i.e., every substance that can be liquid has a freezing point.
7. $\forall\,w,a\;\; w \in Water \land a \in Alcohol \land Volume(w) = Liters(1) \land Volume(a) = Liters(1) \Rightarrow Weight(w) > Weight(a)$ (at the same temperature; more generally one can write $Density(Water) > Density(Alcohol)$ and define weight as density times volume).
