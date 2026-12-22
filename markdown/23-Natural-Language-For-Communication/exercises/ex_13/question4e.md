

Consider the following PCFG:<br>

<blockquote>
<i>S</i> $\rightarrow$ <i>NP</i> <i>VP</i> [1.0]<br>

<i>NP</i> $\rightarrow$ <i>Noun</i> [0.6] $\mid$ <i>Pronoun</i> [0.4]<br>

<i>VP</i> $\rightarrow$ <i>Verb</i> <i>NP</i> [0.8] $\mid$ <i>Modal</i> <i>Verb</i> [0.2]<br>

<i>Noun</i> $\rightarrow$ <b>can</b> [0.1] $\mid$ <b>fish</b> [0.3] $\mid$ ...<br>

<i>Pronoun</i> $\rightarrow$ <b>I</b> [0.4] $\mid$ ...<br>

<i>Verb</i> $\rightarrow$ <b>can</b> [0.01] $\mid$ <b>fish</b> [0.1] $\mid$ ...<br>

<i>Modal</i> $\rightarrow$ <b>can</b> [0.3] $\mid$ ...
</blockquote>

The sentence "I can fish" has two parse trees with this grammar. Explain the semantic difference between the two. Show the two trees, their prior probabilities, and their conditional probabilities, given the sentence.
