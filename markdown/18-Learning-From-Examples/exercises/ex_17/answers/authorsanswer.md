Proof (sketch): Each path from the root to a leaf in a decision tree represents a logical conjunction that results in a classification at the leaf node. We can simply create a decision list by producing one rule to correspond to each such path through the decision tree where the rule in the decision list has the test given by the logical conjunction in the path and the output for the rule is the corresponding classification at the leaf of the path. Thus we produce one rule for each leaf in the decision tree (since each leaf determines a unique path), constructing a decision list that captures the same function represented in the decision tree.

A simple example of a function that can be represented with strictly fewer rules in a decision list than the number of leaves in a minimal sized decision tree is the logical conjunction of two boolean attributes: $A_1 \wedge A_2 \implies T$.

The decision list has the form:

<table style="border-collapse:collapse; margin:0.5em auto">
 <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid">Test</td><td style="padding:2px 8px; text-align:left; border-right:1px solid">If yes</td><td style="padding:2px 8px; text-align:left; border-right:1px solid">If no</td></tr>
 <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid">$A_1 = T \wedge A_2 = T$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">T</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">F</td></tr>
</table>

Note: one could consider this either one rule, or at most two rules if we were to represent it as follows:

<table style="border-collapse:collapse; margin:0.5em auto">
 <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid">Test</td><td style="padding:2px 8px; text-align:left; border-right:1px solid">If yes</td><td style="padding:2px 8px; text-align:left; border-right:1px solid">If no</td></tr>
 <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid; border-top:1px solid">$A_1 = T \wedge A_2 = T$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">T</td><td style="padding:2px 8px; text-align:left; border-right:1px solid; border-top:1px solid">next test</td></tr>
 <tr><td style="padding:2px 8px; text-align:left; border-left:1px solid; border-right:1px solid">$T$</td><td style="padding:2px 8px; text-align:left; border-right:1px solid">F</td><td style="padding:2px 8px; text-align:left; border-right:1px solid"></td></tr>
</table>

In either case, the corresponding decision tree has three leaves.
