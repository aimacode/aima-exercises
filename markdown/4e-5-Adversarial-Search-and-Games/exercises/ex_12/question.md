

Players MAX and MIN are playing a game with a finite depth of possible moves. MAX calculates the minimax value of the root to be $M$. Assume that each player has at least 2 possible actions at every turn and that every distinct sequence of moves leads to a distinct score. Which of the following are true?<br>

1.  Assume MIN is playing suboptimally, and MAX <b>does not</b> know this. The outcome of the game can be better than $M$ (i.e. higher for MAX).<br>

2.  Assume MAX <b>knows</b> player MIN is playing randomly. There exists a policy for MAX such that MAX can guarantee a better outcome than $M$.<br>

3.  Assume MAX <b>knows</b> MIN is playing suboptimally on every move and <b>knows</b> the policy $\pi_{\mathrm{MIN}}$ that MIN is using (MAX knows exactly how MIN will play). There exists a policy for MAX such that MAX can guarantee a better outcome than $M$.<br>

4.  Assume MAX <b>knows</b> MIN is playing suboptimally at all times but <b>does not know</b> the policy $\pi_{\mathrm{MIN}}$ that MIN is using (MAX knows MIN will choose a suboptimal action at each turn, but does not know which suboptimal action). There exists a policy for MAX such that MAX can guarantee a better outcome than $M$.
