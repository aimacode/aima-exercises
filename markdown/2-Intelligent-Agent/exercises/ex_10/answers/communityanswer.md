A **simple reflex agent**. Its percept is the current temperature $T$ (with the setting $s$ as a fixed parameter), and its behavior is two condition-action rules:

- if $T \le s - 3$ then $TurnOn$;
- if $T \ge s + 3$ then $TurnOff$;
- otherwise do nothing.

The action depends only on the current percept. The hysteresis (whether the furnace is on while the temperature is inside the band) is stored in the environment, namely in the state of the furnace, not in the thermostat: inside the band the thermostat simply does not act, so it does not need to remember whether it last turned the furnace on or off.

It would become a model-based reflex agent if its actions had to depend on remembered information, e.g., if it had to send a command at every step ("keep on"/"keep off") and could not perceive the furnace state; it would then have to remember its last command. It is not a goal-based agent: the setting can be described as a goal, but the thermostat does not reason about the future consequences of its actions to reach it; the "goal" is compiled into fixed rules.
