I use the same model as in the answer to the airport-siting exercise (sites $S_1, S_2, S_3$, $AirTraffic \in \{100, 200, 300\}$ thousand flights per year with probabilities $0.3, 0.5, 0.2$, $P(Litigation = major) = 0.3$, $P(Construction = difficult) = 0.2$, costs in millions of dollars, 10 million per death and 10 thousand per seriously affected resident).

**a.** In the action-utility diagram the outcome nodes $Deaths$, $Noise$ and $Cost$ are gone, and $U$ depends directly on $AirportSite$, $AirTraffic$, $Litigation$ and $Construction$. Each entry of its table is the expected utility over the outcome nodes that have been summed out, i.e., for a site $s$ and a traffic $t$ (in thousands of flights),

$$U(s, t, l, c) = -\left(base_s + l_s[l = major] + c_s[c = difficult] + 10\cdot 150\, r_s\frac{t}{100} + 10\, n_s\frac{t}{100}\right) = -\left(base_s + l_s[l = major] + c_s[c = difficult] + a_s t\right),$$

where the traffic coefficient $a_s = 15\,r_s + 0.1\,n_s$ collects deaths and noise: $a = 3.6, 1.55, 1.0$ for $S_1, S_2, S_3$ ($0.6 + 3$, $0.75 + 0.8$, $0.9 + 0.1$). The table has $3\times 3\times 2\times 2 = 36$ entries, e.g., $U(S_1, 300, major, difficult) = -(1800 + 600 + 200 + 1080) = -3680$.

**b.** Since $U$ is linear in $t$, $EU(s) = -(base_s + 0.3\,l_s + 0.2\,c_s + 190\,a_s)$, which gives

$$EU(S_1) = -2704,\quad EU(S_2) = -2744.5,\quad EU(S_3) = -3020\ ,$$

the same values as with the full network, so the best decision is again $S_1$. The computation is shorter, because no outcome node has to be summed out.

**c.** Here the action-utility representation shows its weakness: the noise per aircraft does not appear anywhere in the diagram, so the whole table must be recomputed from the model of the outcomes. Halving the noise term gives $a = 2.1, 1.15, 0.95$ and

$$EU(S_1) = -2419,\quad EU(S_2) = -2668.5,\quad EU(S_3) = -3010.5\ ,$$

so $S_1$ remains the choice.

**d.** In the same way, tripling the weight of noise gives $a = 9.6, 3.15, 1.2$ and

$$EU(S_1) = -3844,\quad EU(S_2) = -3048.5,\quad EU(S_3) = -3058\ ,$$

so the best site becomes $S_2$.

**e.** The VPIs depend only on the expected utilities given each value of the observed variable, which are the same in the two representations, so they are unchanged: in the base model $VPI(AirTraffic) = 37$, $VPI(Litigation) = 50.85$ and $VPI(Construction) = 0$. For instance, with $AirTraffic = 300$ one has $EU(S_1|300) = -(1800 + 180 + 40 + 1080) = -3100$ and $EU(S_2|300) = -(2300 + 90 + 60 + 465) = -2915$, and $S_2$ becomes the best site; with 100 and 200 thousand flights the best site is $S_1$ ($-2380$ and $-2740$), and hence

$$VPI(AirTraffic) = 0.3(-2380) + 0.5(-2740) + 0.2(-2915) + 2704 = 37\ .$$

With the tripled weight of noise they are 46, 39.15 and 104.4, and with halved noise all three are 0.
