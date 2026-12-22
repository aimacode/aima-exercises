**a.** See the pseudocode below. We assume the language has built-in Boolean operators `not`, `and`, `or`, `iff`.

<pre>
<b>function</b> PL-TRUE?(<i>s</i>, <i>m</i>) <b>returns</b> <i>true</i> or <i>false</i>
  <b>if</b> <i>s</i> = <i>True</i> <b>then return</b> <i>true</i>
  <b>else if</b> <i>s</i> = <i>False</i> <b>then return</b> <i>false</i>
  <b>else if</b> SYMBOL?(<i>s</i>) <b>then return</b> LOOKUP(<i>s</i>, <i>m</i>)
  <b>else</b> branch on the operator of <i>s</i>
    &not;: <b>return</b> <b>not</b> PL-TRUE?(ARG1(<i>s</i>), <i>m</i>)
    &or;: <b>return</b> PL-TRUE?(ARG1(<i>s</i>), <i>m</i>) <b>or</b> PL-TRUE?(ARG2(<i>s</i>), <i>m</i>)
    &and;: <b>return</b> PL-TRUE?(ARG1(<i>s</i>), <i>m</i>) <b>and</b> PL-TRUE?(ARG2(<i>s</i>), <i>m</i>)
    &rArr;: (<b>not</b> PL-TRUE?(ARG1(<i>s</i>), <i>m</i>)) <b>or</b> PL-TRUE?(ARG2(<i>s</i>), <i>m</i>)
    &hArr;: PL-TRUE?(ARG1(<i>s</i>), <i>m</i>) <b>iff</b> PL-TRUE?(ARG2(<i>s</i>), <i>m</i>)
</pre>

**b.** There are many possible examples; here are three:

- $A\land P$ is false in the partial model $\{A= false\}$.
- $A\lor P$ is true in the partial model $\{A= true\}$.
- $(A\Rightarrow P) \Leftrightarrow A$ is false in the partial model $\{A= false\}$.

Note that tautologous and contradictory sentences have fixed truth values *regardless* of the model, so they can be given values in any partial model too.

**c.** A general algorithm for partial models must handle the empty partial model, with no assignments. In that case, the algorithm must determine validity and unsatisfiability, which are both co-NP-complete.

**d.** It helps if `and` and `or` evaluate their arguments in sequence, terminating on false or true arguments, respectively. In that case, the algorithm already has the desired properties: in the partial model where $P$ is true and $Q$ is unknown, $P \lor Q$ returns true, and $\lnot P \land Q$ returns false. But the truth values of $Q \lor \lnot Q$, $Q \Rightarrow Q$, and $Q \land \lnot Q$ are not detected.

**e.** Early termination in Boolean operators will provide a very substantial speedup. In most languages, the Boolean operators already have the desired property, so you would have to write special "dumb" versions and observe a slow-down.
