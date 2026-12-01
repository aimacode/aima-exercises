The arm moves in a vertical plane, with the shoulder joint on top of the 60 cm base. Take coordinates $(x, z)$ in that plane with the origin at the foot of the base. Thus, the shoulder is at $(0, 60)$. Let $\varphi_s$ be the angle of the upper arm from the horizontal and $\varphi_e$ the angle of the forearm relative to the upper arm ($\varphi_e = 0$ when the arm is straight), both counterclockwise. The forward kinematics of the end point $(x, z)$ of the forearm is

$$x = 40\cos\varphi_s + 40\cos(\varphi_s+\varphi_e)\ ,\qquad z = 60 + 40\sin\varphi_s + 40\sin(\varphi_s+\varphi_e)\ ,$$

and, by the sum-to-product formulae, it can be written as

$$(x,\ z - 60) = 80\cos(\varphi_e/2)\left(\cos(\varphi_s + \varphi_e/2),\ \sin(\varphi_s + \varphi_e/2)\right)\ ,$$

which shows that the hand is at distance $\rho = 80\cos(\varphi_e/2)$ from the shoulder, in the direction $\varphi_s+\varphi_e/2$ (the two links of equal length form an isosceles triangle). Inverting, with $\rho = \sqrt{x^2+(z-60)^2}$ and $\gamma = {\rm atan2}(z-60, x)$ the polar coordinates of the target with respect to the shoulder, the inverse kinematics is

$$\varphi_e = \pm 2\arccos\left(\frac{\rho}{80}\right)\ ,\qquad \varphi_s = \gamma - \frac{\varphi_e}{2}\ ,$$

defined when $\rho \le 80$ (beyond this distance the target is out of reach), with the angles taken modulo $360^\circ$; the sign of $\varphi_e$ selects the "elbow up" or the "elbow down" solution, which are mirror images of each other with respect to the line from the shoulder to the target.

The solution is unique exactly when $\rho = 80$, i.e., when the target is on the boundary of the workspace and the arm must be fully stretched ($\varphi_e = 0$, $\varphi_s = \gamma$). For $0 < \rho < 80$ there are exactly two solutions, and for $\rho = 0$ (the target at the shoulder, with the arm folded back, $\varphi_e = \pm 180^\circ$) there are infinitely many, since $\varphi_s$ is arbitrary; the last case is excluded in practice by the self-collision of the two links. Joint limits, the floor, the base and other obstacles may of course exclude one of the two solutions, and hence for a real arm the feasible solution may be unique also for $\rho < 80$; this depends on the robot, besides the kinematics.
