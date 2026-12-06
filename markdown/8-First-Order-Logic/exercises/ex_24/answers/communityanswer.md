The domain is the natural numbers.

**1.** $x$ is even if it is the sum of some number with itself:

$$\forall x \ \mathit{Even}(x) \Leftrightarrow \exists y \ x = y + y .$$

**2.** $x$ is prime if it is greater than 1 and has no factorization other than the trivial one:

$$\forall x \ \mathit{Prime}(x) \Leftrightarrow 1 \lt x \land \forall y, z \ (y \times z = x \Rightarrow y = 1 \lor z = 1) .$$

**3.** Goldbach's conjecture is about even numbers greater than 2 (0 and 2 are even but are not sums of two primes):

$$\forall x \ \mathit{Even}(x) \land 1 + 1 \lt x \Rightarrow \exists p, q \ \mathit{Prime}(p) \land \mathit{Prime}(q) \land x = p + q .$$
