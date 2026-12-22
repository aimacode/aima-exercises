

Consider two particle filtering implementations:<br>

<b>Implementation 1:</b> Initialize particles by sampling from initial state distribution and assigning uniform weights.<br>

1. Propagate particles, retaining weights<br>

2. Resample according to weights<br>

3. Weight according to observations<br>

<b>Implementation 2:</b> Initialize particles by sampling from initial state distribution.<br>

1. Propagate unweighted particles<br>

2. Weight according to observations<br>

3. Resample according to weights<br>

[<i>true</i> or <i>false</i>] Implementation 2 will typically provide a better approximation of the estimated distribution than implementation 1.<br>

[<i>true</i> or <i>false</i>] If the transition model is deterministic then both implementations provide equally good estimates of the distribution.<br>

[<i>true</i> or <i>false</i>] If the observation model is deterministic then both implementations provide equally good estimates of the distribution.
