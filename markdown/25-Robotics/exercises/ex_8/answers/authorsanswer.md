**a.** The configurations of the robots are shown by the black dots in the figure below.

<figure id="3robot-configuration-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseConf1.svg" alt="exerciseConf1" style="max-width:32%">
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseConf3.svg" alt="exerciseConf3" style="max-width:32%">
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseConf6.svg" alt="exerciseConf6" style="max-width:32%">
  <figcaption><center><b>Configuration of the robots.</b></center></figcaption>
</figure>

**b.** The same figure also answers the second part of this exercise: it shows the configuration space of the robot arm constrained by the self-collision constraint and the constraint imposed by the obstacle.

**c.** and **d.** The three workspace obstacles, together with the arm configurations of the black dots of (d)&ndash;(f), are shown in the figure below.

<figure id="workspace-obstacles-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseRobot2.svg" alt="exerciseRobot2" style="max-width:32%">
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseRobot4.svg" alt="exerciseRobot4" style="max-width:32%">
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseRobot5.svg" alt="exerciseRobot5" style="max-width:32%">
  <figcaption><center><b>Workspace obstacles.</b></center></figcaption>
</figure>

**e.** This question is a great mind teaser that illustrates the difficulty of robot motion planning! Unfortunately, for an arbitrary robot, a planar obstacle can decompose the workspace into *any* number of disconnected subspaces. To see, imagine a 1-DOF rigid robot that moves on a horizontal rod, and possesses $N$ upward-pointing fingers, like a giant fork. A single planar obstacle protruding vertically into one of the free-spaces between the fingers could effectively separate the configuration space into $N+1$ disjoint subspaces. A second DOF will not change this.

More interesting is the robot arm used as an example throughout this book. By slightly extending the vertical obstacles protruding into the robot's workspace we can decompose the configuration space into five disjoint regions. The following figures show the configuration space along with representative configurations for each of the five regions.

<figure>
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseRegionsConf.svg" alt="exerciseRegionsConf" style="max-width:32%">
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseRegionsArm1of5.svg" alt="exerciseRegionsArm1of5" style="max-width:32%">
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseRegionsArm2of5.svg" alt="exerciseRegionsArm2of5" style="max-width:32%">
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseRegionsArm3of5.svg" alt="exerciseRegionsArm3of5" style="max-width:32%">
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseRegionsArm4of5.svg" alt="exerciseRegionsArm4of5" style="max-width:32%">
  <img src="https://aimacode.github.io/aima-exercises/figures/exerciseRegionsArm5of5.svg" alt="exerciseRegionsArm5of5" style="max-width:32%">
  <figcaption><center><b>Configuration space for each of the five regions.</b></center></figcaption>
</figure>

Is five the maximum for any planar object that protrudes into the workspace of this particular robot arm? We honestly do not know; but we offer a \$1 reward for the first person who presents to us a solution that decomposes the configuration space into six, seven, eight, nine, or ten disjoint regions. For the reward to be claimed, all these regions must be clearly disjoint, and they must be a two-dimensional manifold in the robot's configuration space.

For non-planar objects, the configuration space is easily decomposed into any number of regions. A circular object may force the elbow to be just about maximally bent; the resulting free space would then be a very narrow pipe that leaves the shoulder largely unconstrained, but confines the elbow to a narrow range. This pipe is then easily chopped into pieces by small dents in the circular object; the number of such dents can be increased without bounds.
