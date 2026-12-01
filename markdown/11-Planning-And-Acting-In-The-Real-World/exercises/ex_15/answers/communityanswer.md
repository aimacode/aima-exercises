As in Exercise 11.14, the patient has either dehydration or disease $D$, so the initial belief state contains two worlds, $w_1 = \{Dehydrated, \lnot Disease\}$ and $w_2 = \{\lnot Dehydrated, Disease\}$, and the goal is $\lnot Dehydrated \land \lnot Disease \land \lnot SideEffect$. The new action is

$$Action(Test,\ \textsc{Effect}: (\textbf{when}\ Disease: CultureGrowth) \land Known(CultureGrowth)),$$

i.e., after the test the agent perceives whether the culture grows, which happens exactly when the disease is present. A conditional plan that solves the problem is

```
Test
if CultureGrowth then Medicate     (world w2: the disease is cured)
else Drink                         (world w1: the dehydration is cured)
```

In each branch the agent knows which world it is in, and does only the action that cures it; $Medicate$ is used only in the branch where the patient has the disease, and never when the patient is dehydrated, so the side effect cannot occur. Compared with the sensorless plan of Exercise 11.14 ($Drink$, then $Medicate$), which always medicates, the conditional plan uses $Medicate$ only when it is needed (in one world out of two), and it is also one step shorter in each branch after the test. An AND-OR search over the belief states, with $Test$ splitting the belief state by the percept, finds this plan.
