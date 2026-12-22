

A vehicle is trying to identify the situation of the world around it using a set of sensors located around the vehicle. Each sensor reading is based off of an object's location (LOC) and an object's movement (MOVE). The sensor reading will then produce various values for its predicted location, predicted movement, and image rendered, which is then sent back to the user. The vehicle takes an action, and we assign some utility to the action based on the object's location and movement. Possible actions are MOVE TOWARDS, MOVE AWAY, and STOP.<br>

1.  For this part only, suppose the decision network faced by the vehicle is the following.<br>

    <img src="https://aimacode.github.io/aima-exercises/figures/fa19_final_VPI1.png" alt="fa19_final_VPI1" style="width:480px"><br>

    &emsp;(i) Based on the diagram above, is it <b>possibly</b> true that $VPI (SMove, SRead) \gt VPI (SRead)$ ?<br>

    &emsp;(ii) Based on the diagram above, is it <b>necessarily</b> true that $VPI(SRead) = 0$?<br>

2.  For the remainder of this problem, let's assume that your startup has less money, so we use a simpler sensor network. One possible sensor network can be represented as follows.<br>

    <img src="https://aimacode.github.io/aima-exercises/figures/fa19_final_VPI2.png" alt="fa19_final_VPI2" style="width:384px"><br>

    You have distributions of $P(LOC)$, $P(MOVE)$, $P(SRead| LOC, MOVE)$, $P(SLoc | SRead)$ and utility values $U(ACTION, LOC, MOVE)$. What is the equation for determining the expected utility for some ACTION $a$?<br>

3.  Your colleague Bob invented a new sensor to observe values of $SLoc$.<br>

    &emsp;(i) Suppose that your company had no sensors till this point. What is $VPI (SLoc)$ in terms of the given distributions?<br>

    &emsp;(ii) Gaagle, an established company, wants to sell your startup a device that gives you $SRead$. Given that you already have Bob's device (that gives you $SLoc$), what is the maximum amount of money you should pay for Gaagle's device? Suppose you value \$1 at 1 utility.
