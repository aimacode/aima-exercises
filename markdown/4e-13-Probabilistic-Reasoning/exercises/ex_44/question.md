

You are an exobiologist, studying the wide range of life in the universe. You are also an avid dancer and have an excellent model of the way species invent dancing. The key variables are:<br>

Sound sensing (S): Whether or not a species has the ability to sense sound<br>

Cold climate (C): Whether or not the native planet of the species has cold weather<br>

Music (M): Whether or not the species invented music<br>

Non-verbal communication (N): Whether or not the species has any form of non-verbal communication<br>

You model the relationships between these variables and <b>dancing (D)</b> using the Bayes net specified in Figure 1.<br>

You want to know how likely it is for a dancing, sound-sensing species to invent music, according to this Bayes net. You decide to do inference via sampling. You use prior sampling to draw the ten samples in the middle of Figure 1.<br>

1.  Based on rejection sampling using these samples, what is the answer to your query $P(-m \mid +d, +s)$?<br>

2.  While your sampling method has worked fairly well in many cases, for rare cases (like species that can't sense sound) your results are less accurate as rejection sampling rejects almost all of the data. You decide to use likelihood weighting instead. The conditional probabilities of the Bayes net are listed in Figure 2. You now wish to compute the probability that a species that has no sound-sensing ($-s$) or dancing ($-d$) nonetheless has music ($+m$), using likelihood weighting. I.e., you want $P(+m \mid -s,-d)$. You draw the four samples on the right of Figure 1, using likelihood weighting. For each of these samples, indicate its weight.<br>

3.  Compute the answer to your query, $P(+m \mid -s,-d)$, using likelihood weighting with these samples.<br>

<figure id="danc-figure-1">
  <img src="https://aimacode.github.io/aima-exercises/figures/danc-figure-1.svg" alt="danc-figure-1" style="max-width:100%">
  <figcaption><center><b>Figure 1: The Bayes net for dancing aliens, ten samples drawn by prior sampling (middle), and four samples drawn by likelihood weighting (right).</b></center></figcaption>
</figure>

<figure id="danc-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/danc-figure.svg" alt="danc-figure" style="max-width:100%">
  <figcaption><center><b>Figure 2: CPTs for dancing aliens.</b></center></figcaption>
</figure>
