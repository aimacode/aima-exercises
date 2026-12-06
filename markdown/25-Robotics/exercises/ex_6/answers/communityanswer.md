**Coordinates.** The arm of the figure moves in a vertical plane: the base is a vertical post of length 70 cm with the shoulder joint at its top, then the upper arm ($l_1 = 50$ cm), the elbow joint, and the forearm ($l_2 = 50$ cm) ending at the gripper. Put the origin at the foot of the base, with $x$ horizontal and $z$ vertical in the plane of the arm, so the shoulder is at $(0, 70)$. Let $\varphi_s$ be the angle of the upper arm measured from the horizontal and $\varphi_e$ the angle of the forearm relative to the upper arm (0 when the arm is straight). The forward kinematics are

$$x = 50\cos\varphi_s + 50\cos(\varphi_s + \varphi_e)\ , \qquad z = 70 + 50\sin\varphi_s + 50\sin(\varphi_s + \varphi_e)\ .$$

**Inverse kinematics.** Given a desired gripper position $(x, z)$, let $d^2 = x^2 + (z - 70)^2$ be the squared distance from the shoulder. By the law of cosines on the triangle shoulder–elbow–gripper, $d^2 = 50^2 + 50^2 + 2\cdot 50\cdot 50\cos\varphi_e$, hence

$$\varphi_e = \pm\arccos\left(\frac{d^2}{5000} - 1\right)\ .$$

Because the two links have equal length, the triangle is isosceles and the upper arm makes an angle $\varphi_e/2$ with the line from the shoulder to the gripper, so

$$\varphi_s = \operatorname{atan2}(z - 70,\ x) - \frac{\varphi_e}{2}\ .$$

(For unequal links the general formula is $\varphi_s = \operatorname{atan2}(z-70, x) - \operatorname{atan2}(l_2\sin\varphi_e,\ l_1 + l_2\cos\varphi_e)$, which reduces to this one when $l_1 = l_2$.) The two signs of $\varphi_e$ give the "elbow up" and "elbow down" solutions, mirror images of each other about the line from shoulder to gripper.

**Existence and uniqueness.** A solution exists iff $0 \le d \le 100$ cm, i.e., the target is within reach of the shoulder (and, physically, the joint limits and collisions with the base and the floor, which I ignore, allow it).

- If $0 < d < 100$, there are exactly two solutions ($\varphi_e \ne 0$ and $\varphi_e \ne \pm\pi$).
- If $d = 100$ (the arm fully stretched, $\varphi_e = 0$), the two solutions coincide and the solution is **unique**: $\varphi_e = 0$, $\varphi_s = \operatorname{atan2}(z - 70, x)$.
- If $d = 0$ (the target is the shoulder itself), $\varphi_e = \pi$ (the arm folded back on itself) and $\varphi_s$ is arbitrary: infinitely many solutions.

So the solution is unique exactly when the target lies on the circle of radius 100 cm around the shoulder, $x^2 + (z - 70)^2 = 100^2$ (with angles taken modulo $2\pi$). If the joints have limited ranges, e.g., the elbow can bend only one way, then the solution is also unique for $0 < d < 100$, since one of the two candidates is excluded.
