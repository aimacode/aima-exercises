**a.** We apply the forward algorithm to compute these probabilities.

$$\begin{aligned}  P(S_0) &= \langle 0.7, 0.3 \rangle \\  P(S_1)  &= \sum_{s_0} P(S_1|s_0) P(s_0) \\     &= \left(\langle 0.8, 0.2 \rangle 0.7 + \langle 0.3, 0.7 \rangle 0.3 \right) \\     &= \langle 0.65, 0.35 \rangle \\  P(S_1|e_1) &= \alpha\, P(e_1|S_1) P(S_1)\\     &= \alpha\, \langle 0.8 \times 0.9, 0.3 \times 0.7 \rangle \langle 0.65, 0.35 \rangle \\     &= \alpha\, \langle 0.72, 0.21 \rangle \langle 0.65, 0.35 \rangle \\     &= \langle 0.8643, 0.1357 \rangle \\  P(S_2|e_1) &= \sum_{s_1} P(S_2|s_1) P(s_1|e_1) \\     &= \langle 0.7321, 0.2679 \rangle \\  P(S_2|e_{1:2}) &= \alpha\, P(e_2|S_2) P(S_2|e_1) \\      &= \langle 0.5010, 0.4990 \rangle \\  P(S_3|e_{1:2}) &= \sum_{s_2} P(S_3|s_2) P(s_2|e_{1:2}) \\      &= \langle 0.5505, 0.4495 \rangle \\  P(S_3|e_{1:3}) &= \alpha\, P(e_3|S_3) P(S_3|e_{1:2}) \\      &= \langle 0.1045, 0.8955 \rangle \end{aligned}$$

Similar to many students during the course of the school term, the student observed here seems to have a higher likelihood of being sleep deprived as time goes on!

**b.** First we compute the backwards messages:

$$\begin{aligned}  P(e_3|S_3)  &= \langle 0.2 \times 0.1, 0.7 \times 0.3 \rangle \\      &= \langle 0.02, 0.21 \rangle \\  P(e_{3}|S_2) &= \sum_{s_3} P(e_3|s_3) P(s_3|S_2) \\      &= \langle 0.02 \times 0.8 + 0.21 \times 0.2, 0.02 \times 0.3 + 0.21 \times 0.7 \rangle \\      &= \langle 0.058, 0.153 \rangle \\  P(e_{2:3}|S_1) &= \sum_{s_2} P(e_2|s_2) P(e_3|s_2) P(s_2|S_1) \\      &= \langle 0.0233, 0.0556 \rangle \end{aligned}$$

Then we combine these with the forwards messages computed previously and normalize:

$$\begin{aligned}  P(S_1|e_{1:3}) &= \alpha\, P(S_1|e_1) P(e_{2:3}|S_1) \\      &= \langle 0.7277, 0.2723 \rangle \\  P(S_2|e_{1:3}) &= \alpha\, P(S_2|e_{1:2}) P(e_{3}|S_2) \\      &= \langle 0.2757, 0.7243 \rangle \\  P(S_3|e_{1:3}) &= \langle 0.1045, 0.8955 \rangle \end{aligned}$$

**c.** The smoothed analysis places the time the student started sleeping poorly one step earlier than the filtered analysis, integrating future observations indicating lack of sleep at the last step.
