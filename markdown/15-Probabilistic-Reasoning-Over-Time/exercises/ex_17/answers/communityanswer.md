The model is that of exercise 15.15, with $S_t$ for $EnoughSleep_t$, $P(s_0) = 0.7$, $P(s_t \mid s_{t-1}) = 0.8$, $P(s_t \mid \lnot s_{t-1}) = 0.3$, and the evidence likelihoods $P(\mathbf{e}_1 \mid S_1) = \langle 0.8\cdot 0.9,\ 0.3\cdot 0.7\rangle = \langle 0.72, 0.21\rangle$, $P(\mathbf{e}_2 \mid S_2) = \langle 0.2\cdot 0.9,\ 0.7\cdot 0.7\rangle = \langle 0.18, 0.49\rangle$ and $P(\mathbf{e}_3 \mid S_3) = \langle 0.2\cdot 0.1,\ 0.7\cdot 0.3\rangle = \langle 0.02, 0.21\rangle$.

**a.** Each filtering step predicts and then weighs by the evidence (cf. the forward recursion of section 15.2); for $t = 1$ the prediction is $P(s_1) = 0.7\cdot 0.8 + 0.3\cdot 0.3 = 0.65$, and

$$\mathbf{P}(S_1 \mid \mathbf{e}_1) = \alpha\langle 0.65\cdot 0.72,\ 0.35\cdot 0.21\rangle = \alpha\langle 0.468, 0.0735\rangle = \langle 0.8643, 0.1357\rangle\ .$$

For $t = 2$ the prediction is $0.8643\cdot 0.8 + 0.1357\cdot 0.3 = 0.7321$, and

$$\mathbf{P}(S_2 \mid \mathbf{e}_{1:2}) = \alpha\langle 0.7321\cdot 0.18,\ 0.2679\cdot 0.49\rangle = \alpha\langle 0.1318, 0.1313\rangle = \langle 0.5010, 0.4990\rangle\ .$$

For $t = 3$ the prediction is $0.5010\cdot 0.8 + 0.4990\cdot 0.3 = 0.5505$, and

$$\mathbf{P}(S_3 \mid \mathbf{e}_{1:3}) = \alpha\langle 0.5505\cdot 0.02,\ 0.4495\cdot 0.21\rangle = \alpha\langle 0.0110, 0.0944\rangle = \langle 0.1045, 0.8955\rangle\ .$$

**b.** The backward messages are $\mathbf{b}_{4:3} = \langle 1, 1\rangle$,

$$\mathbf{b}_{3:3} = \langle 0.8\cdot 0.02 + 0.2\cdot 0.21,\ 0.3\cdot 0.02 + 0.7\cdot 0.21\rangle = \langle 0.058, 0.153\rangle\ ,$$

$$\mathbf{b}_{2:3} = \langle 0.8\cdot 0.18\cdot 0.058 + 0.2\cdot 0.49\cdot 0.153,\ 0.3\cdot 0.18\cdot 0.058 + 0.7\cdot 0.49\cdot 0.153\rangle = \langle 0.02335, 0.05561\rangle\ ,$$

and multiplying them by the forward messages of part a and normalizing gives

$$\mathbf{P}(S_1 \mid \mathbf{e}_{1:3}) = \langle 0.7277, 0.2723\rangle\ ,\qquad \mathbf{P}(S_2 \mid \mathbf{e}_{1:3}) = \langle 0.2757, 0.7243\rangle\ ,\qquad \mathbf{P}(S_3 \mid \mathbf{e}_{1:3}) = \langle 0.1045, 0.8955\rangle\ ,$$

the last one equal to the filtered estimate since $\mathbf{b}_{4:3} = \langle 1, 1\rangle$.

**c.** The smoothed probabilities of enough sleep are lower than the filtered ones, 0.7277 against 0.8643 for $t = 1$ and 0.2757 against 0.5010 for $t = 2$: the red eyes (3.5 times as likely without enough sleep) and the sleeping in class (3 times as likely) of day 3 are evidence of a sleepless night 3, and since the state is persistent ($P(s_t \mid s_{t-1}) = 0.8$, $P(\lnot s_t \mid \lnot s_{t-1}) = 0.7$), a sleepless night 3 makes a sleepless night 2, and to a lesser extent night 1, more likely. This change is larger for $t = 2$, which is closer to the new evidence and whose filtered estimate was undecided, than for $t = 1$, whose own evidence (no red eyes, no sleeping in class) remains fairly strong, although the red eyes of day 2 now also count against it.
