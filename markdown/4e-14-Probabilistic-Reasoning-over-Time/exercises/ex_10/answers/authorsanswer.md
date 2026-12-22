Particle Filtering works better in large state space settings where we wish to prioritize runtime over accuracy.

Exact HMM inference scales with the state space. For particle filtering, the number of particles determines the time complexity and quality of the approximation. Large (even continuous) state spaces can be approximated by a much smaller number of particles.
