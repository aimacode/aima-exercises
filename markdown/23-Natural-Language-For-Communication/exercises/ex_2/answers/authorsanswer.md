The prior is represented by rules such as

$$P(N_0 = A):\qquad S \rightarrow A\ S_A$$

where $S_A$ means "rest of sentence after an $A$." Transitions are represented as, for example,

$$P(N_{t+1} = B \mid N_t = A):\qquad S_A \rightarrow B\ S_B$$

and the sensor model is just the lexical rules such as

$$P(W_t = \text{is} \mid N_t = A):\qquad A \rightarrow \text{is}\ .$$

For the sentence to end, we also need rules such as $S_A \rightarrow \epsilon$, with the probability that the sentence ends after an $A$ (the HMM needs this too, e.g., as a transition to a stop state); the probabilities of the transition rules for $S_A$ are then scaled so that all the rules for $S_A$ sum to 1.
