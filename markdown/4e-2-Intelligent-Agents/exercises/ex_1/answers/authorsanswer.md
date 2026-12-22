The following are just some of the many possible definitions that can be written:

- *Agent*: an entity that perceives and acts; or, one that *can be viewed* as perceiving and acting. Essentially any object qualifies; the key point is the way the object implements an agent function. (Note: some authors restrict the term to *programs* that operate *on behalf of* a human, or to programs that can cause some or all of their code to run on other machines on a network, as in **mobile agents**.)

- *Environment*: the world in which the agent is situated, on which the agent's actuators produce effects and from which the agent's sensors receive percepts.

- *Sensor*: part of the agent whose state is affected by the environment and whose state can enter into the agent's computations directly as a value.

- *Actuator*: part of the agent whose state can be set by the agent's computations and affects the environment.

- *Percept*: the observed value of the sensor state (usually, all the sensors taken together) at a given time.

- *Agent function*: given an agent viewed as a fixed physical object, the function that specifies the agent's action in response to every possible percept sequence.

- *Agent program*: that program which, combined with a machine architecture, produces an agent function. In our simple designs, the program takes a new percept on each invocation and returns an action. Note that the agent program is generally not simply "implementing" the agent function exactly, because the program may take more than one time step to return an action.
