

The circuit representation in the chapter is more detailed than
necessary if we care only about circuit functionality. A simpler
formulation describes any $m$-input, $n$-output gate or circuit using a
predicate with $m+n$ arguments, such that the predicate is true exactly
when the inputs and outputs are consistent. For example, NOT gates are
described by the binary predicate ${\mathit{NOT}}(i,o)$, for which
${\mathit{NOT}}(0,1)$ and ${\mathit{NOT}}(1,0)$ are known. Compositions of gates are
defined by conjunctions of gate predicates in which shared variables
indicate direct connections. For example, a NAND circuit can be composed
from ${\mathit{AND}}$s and ${\mathit{NOT}}$s:

$${\forall\,i_1,i_2,o_a,o\;\;} {\mathit{AND}}(i_1,i_2,o_a) \land {\mathit{NOT}}(o_a,o) {\:\;{\Rightarrow}\:\;}{\mathit{NAND}}(i_1,i_2,o)\ .$$

Using this representation, define the one-bit adder in
Figure <a class="insideBookFigRef" href="#">adder-figure</a> and the four-bit adder in
Figure <a class="insideExercisesFigRef" href="#4bit-adder-figure">4bit-adder-figure</a>, and explain what queries you
would use to verify the designs. What kinds of queries are
<i>not</i> supported by this representation that
<i>are</i> supported by the representation in
Section <a class="sectionRef" title="" href="#">circuits-section</a>?

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/adder-figure.svg" alt="adder-figure" style="max-width:70%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/adder-figure.svg">adder-figure</a></small></figcaption>
</figure>

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/4bit-adder.svg" alt="4bit-adder-figure" style="max-width:70%">
  <figcaption><small>Figure <a class="insideExercisesFigRef" href="https://aimacode.github.io/aima-exercises/figures/4bit-adder.svg">4bit-adder-figure</a></small></figcaption>
</figure>
