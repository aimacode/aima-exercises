**First version (A: 0.4, B: 0.6).** The Bayesian chooses the action of maximum expected utility, averaging over all hypotheses. Taking both drugs cures the patient whichever disease it is, at a small cost and with no side effects, so the expected utility of "both" is essentially that of certain survival, while "anti-B only" survives with probability 0.6 and "anti-A only" with 0.4. The Bayesian takes both drugs.

The maximum-likelihood statistician acts as if the most probable hypothesis, B (0.6), were true, so takes only the anti-B drug and dies with probability 0.4.

**Second version (A: 0.4, dextro-B: 0.3, levo-B: 0.3).** For the Bayesian nothing changes: the probability that anti-B is needed is still $0.3 + 0.3 = 0.6$, and taking both drugs is still optimal.

The ML statistician now finds that the most likely single hypothesis is A (0.4 > 0.3), so takes only the anti-A drug and dies with probability 0.6.

The example shows that the ML choice depends on how the hypothesis space is partitioned, here by a split that is irrelevant to the decision, while the Bayesian decision depends only on the probabilities of the outcomes that matter. Using a single hypothesis also ignores the asymmetry of the costs: when a wrong choice is fatal and hedging is cheap, one should hedge.
