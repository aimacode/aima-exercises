

In the game of football ("soccer" in the US), a player who is awarded a penalty kick scores about 3/4 of the time. Suppose we model a penalty kick as a game between two players, the shooter, $S$, and the goalkeeper, $G$. The shooter has 4 possible actions:<br>

LC:: Aim for left corner of the goal.<br>

LM:: Aim for left middle of the goal.<br>

RM:: Aim for right middle of the goal.<br>

RC:: Aim for right corner of the goal.<br>

Aiming for a corner risks missing the net completely, but if the shot is on target it is difficult for the goalkeeper to make a save. Aiming more in the middle gives less risk of missing the net, but more chance for a save. The goalkeeper has 3 possible actions:<br>

L:: Lean to the shooter's left.<br>

M:: Stay in the middle.<br>

R:: Lean to the shooter's right.<br>

Leaning to one side as the shooter strikes the ball makes it easier to reach a shot to that side, but harder to reach a shot to the other side. The expected percent of goals scored, is as follows:<br>

<div style="text-align:center">
<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:left"></td><td style="padding:2px 8px; text-align:left"><b>L</b></td><td style="padding:2px 8px; text-align:left"><b>M</b></td><td style="padding:2px 8px; text-align:left"><b>R</b></td></tr>
  <tr><td style="padding:2px 8px; text-align:left"><b>LC</b></td><td style="padding:2px 8px; text-align:left">65</td><td style="padding:2px 8px; text-align:left">80</td><td style="padding:2px 8px; text-align:left">85</td></tr>
  <tr><td style="padding:2px 8px; text-align:left"><b>LM</b></td><td style="padding:2px 8px; text-align:left">50</td><td style="padding:2px 8px; text-align:left">55</td><td style="padding:2px 8px; text-align:left">90</td></tr>
  <tr><td style="padding:2px 8px; text-align:left"><b>RM</b></td><td style="padding:2px 8px; text-align:left">90</td><td style="padding:2px 8px; text-align:left">55</td><td style="padding:2px 8px; text-align:left">50</td></tr>
  <tr><td style="padding:2px 8px; text-align:left"><b>RC</b></td><td style="padding:2px 8px; text-align:left">85</td><td style="padding:2px 8px; text-align:left">80</td><td style="padding:2px 8px; text-align:left">65</td></tr>
</table>
</div>

Football is a zero-sum game, so these are the values for $S$, and the negative of these are the values for $G$. What are equilibrium strategies for $S$ and $G$ and what is the outcome of the game?<br>

Also, can you come up with a slightly different payoff matrix that results in equilibrium strategies where both players use at least three of their available actions at least some of the time?
