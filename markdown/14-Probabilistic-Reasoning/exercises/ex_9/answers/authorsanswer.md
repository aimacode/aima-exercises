Adding variables to an existing net can be done in two ways. Formally speaking, one should insert the variables into the variable ordering and rerun the network construction process from the point where the first new variable appears. Informally speaking, one never really builds a network by a strict ordering. Instead, one asks what variables are direct causes or influences on what other ones, and builds local parent/child graphs that way. It is usually easy to identify where in such a structure the new variable goes, but one must be very careful to check for possible induced dependencies downstream.

**a.** $IcyWeather$ is not caused by any of the car-related variables, so needs no parents. It directly affects the battery and the starter motor. $StarterMotor$ is an additional precondition for $Starts$. The new network is shown in Figure 1.

**b.** Reasonable probabilities may vary a lot depending on the kind of car and perhaps the personal experience of the assessor. The following values indicate the general order of magnitude and relative values that make sense:

- A reasonable prior for IcyWeather might be 0.05 (perhaps depending on location and season).
- $P(Battery|IcyWeather) = 0.95$, $P(Battery|\lnot IcyWeather) = 0.997$.
- $P(StarterMotor|IcyWeather) = 0.98$, $P(StarterMotor|\lnot IcyWeather) = 0.999$.
- $P(Radio|Battery) = 0.9999$, $P(Radio|\lnot Battery) = 0.05$.
- $P(Ignition|Battery) = 0.998$, $P(Ignition|\lnot Battery) = 0.01$.
- $P(Gas) = 0.995$.
- $P(Starts|Ignition,StarterMotor,Gas) = 0.9999$, other entries 0.0.
- $P(Moves|Starts) = 0.998$.

**c.** With 8 Boolean variables, the joint has $2^8 - 1$ = 255 independent entries.

**d.** Given the topology shown in Figure 1, the total number of independent CPT entries is 1+2+2+2+2+1+8+2= 20.

**e.** The CPT for $Starts$ describes a set of nearly necessary conditions that are together almost sufficient. That is, all the entries are nearly zero except for the entry where all the conditions are true. That entry will be not quite 1 (because there is always some other possible fault that we didn't think of), but as we add more conditions it gets closer to 1. If we add a $Leak$ node as an extra parent, then the probability is exactly 1 when all parents are true. We can relate noisy-AND to noisy-OR using de Morgan's rule: $A \land B \equiv \lnot (\lnot A \lor \lnot B)$. That is, noisy-AND is the same as noisy-OR except that the polarities of the parent and child variables are reversed. In the noisy-OR case, we have

$$P(Y= true|x_1,\ldots,x_k) = 1 - \prod_{\{i: x_i= true\}} q_i$$

where $q_i$ is the probability that the *presence* of the $i$th parent *fails* to cause the child to be *true*. In the noisy-AND case, we can write

$$P(Y= true|x_1,\ldots,x_k) = \prod_{\{i: x_i= false\}} r_i$$

where $r_i$ is the probability that the *absence* of the $i$th parent *fails* to cause the child to be *false* (e.g., it is magically bypassed by some other mechanism).

<figure id="car-starts2-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/car-starts2.svg" alt="car-starts2" style="max-width:100%">
  <figcaption><center><b>Figure 1: Car network amended to include $IcyWeather$ and $StarterMotor$.</b></center></figcaption>
</figure>
