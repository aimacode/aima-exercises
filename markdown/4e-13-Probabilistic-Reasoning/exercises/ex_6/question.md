

For the following Bayes nets, add the <i>minimal</i> number of arrows such that the resulting structure is able to represent all distributions that satisfy the stated independence and non-independence constraints (note these are constraints on the Bayes net <i>structure</i>, so each non-independence constraint should be interpreted as disallowing all structures that make the given independence assumption). If no arrows are needed, write "none needed." If no such Bayes net is possible, write "not possible."<br>

1.  See Figure 1 (a). <b>Constraints:</b><br>

    <ul>
      <li>
        $A \perp\!\!\!\perp B$
      </li>
      <li>
        not $A \perp\!\!\!\perp B \,|\, \{C\}$
      </li>
    </ul>

2.  See Figure 1 (b). <b>Constraints:</b><br>

    <ul>
      <li>
        $A \perp\!\!\!\perp D \,|\, \{C\}$
      </li>
      <li>
        $A \perp\!\!\!\perp B$
      </li>
      <li>
        $B \perp\!\!\!\perp C$
      </li>
      <li>
        not $A \perp\!\!\!\perp B \,|\, \{D\}$
      </li>
    </ul>

3.  See Figure 1 (b). <b>Constraints:</b><br>

    <ul>
      <li>
        $A \perp\!\!\!\perp B$
      </li>
      <li>
        $C \perp\!\!\!\perp D \,|\, \{A, B\}$
      </li>
      <li>
        not $C \perp\!\!\!\perp D \,|\, \{A\}$
      </li>
      <li>
        not $C \perp\!\!\!\perp D \,|\, \{B\}$
      </li>
    </ul>

<figure id="minb-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/fa12_final_bayes_nets_empty_3.svg" alt="fa12_final_bayes_nets_empty_3" style="width:45%">
  <img src="https://aimacode.github.io/aima-exercises/figures/fa12_final_bayes_nets_empty.svg" alt="fa12_final_bayes_nets_empty" style="width:45%">
  <figcaption><center><b>Figure 1: Figure for Exercise <a class="exerciseRef" title="" href="#">13.MINB</a>.</b></center></figcaption>
</figure>
