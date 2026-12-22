

Consider the problem of deciding whether a propositional logic sentence is true in a given model.<br>

1.  Write a recursive algorithm <span style="font-variant:small-caps">PL-True?</span>(<i>s</i>,<i>m</i>) that returns <i>true</i> if and only if the sentence $s$ is true in the model $m$ (where $m$ assigns a truth value for every symbol in $s$). The algorithm should run in time linear in the size of the sentence. (Alternatively, use a version of this function from the online code repository.)<br>

2.  A <i>partial</i> model is one that specifies a truth value for a subset of the symbols. Give three examples of (non-tautologous, non-contradictory) sentences and associated (non-empty) partial models such that the sentence can be determined to be true or false in the partial model.<br>

3.  Show that the truth value (if any) of a sentence in a partial model cannot be determined efficiently in general.<br>

4.  Modify your <span style="font-variant:small-caps">PL-True?</span> algorithm so that it can sometimes judge truth from partial models, while retaining its recursive structure and linear run time. Give three examples of sentences whose truth in a partial model is <i>not</i> detected by your algorithm.<br>

5.  Investigate whether the modified algorithm makes <span style="font-variant:small-caps">TT-Entails?</span> more efficient.
