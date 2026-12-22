

Here is pseudocode for three agent programs A, B, C:<br>

<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:left"><div style="display:inline-block; border:1px solid; padding:2px 6px; text-align:left"><div style="display:inline-block; vertical-align:top; width:125px"> <b>function</b> A(percept)<br> <b>return</b> $f_A$() </div></div></td><td style="padding:2px 8px; text-align:left"><div style="display:inline-block; border:1px solid; padding:2px 6px; text-align:left"><div style="display:inline-block; vertical-align:top; width:125px"> <b>function</b> B(percept)<br> <b>return</b> $f_B$(percept) </div></div></td><td style="padding:2px 8px; text-align:left"><div style="display:inline-block; border:1px solid; padding:2px 6px; text-align:left"><div style="display:inline-block; vertical-align:top; width:211px"> <b>function</b> C(percept)<br> <b>persistent</b>: percepts, initially []<br> percepts $\leftarrow$ <b>push</b>(percept,percepts)<br> <b>return</b> $f_C$(percepts) </div></div></td></tr>
</table>

In each of these agents, the function $f$ is some arbitrary, possibly randomized, function of its inputs with no internal state of its own; the agent program runs on a computer with unbounded memory but finite clock speed. We'll assume also that the environment and its performance measure are computable.<br>

1.  Suppose the environment is fully observable, deterministic, discrete, single-agent, and static. For which agents, if any, is it the case that, for <i>every</i> such environment, there is <i>some</i> way to choose $f$ such that the agent is perfectly rational?<br>

2.  Suppose the environment is <i>partially</i> observable, deterministic, discrete, single-agent, and static. For which agents, if any, is it the case that, for <i>every</i> such environment, there is <i>some</i> way to choose $f$ such that the agent is perfectly rational?<br>

3.  Suppose the environment is partially observable, <i>stochastic</i>, discrete, single-agent, and <i>dynamic</i>. For which agents, if any, is it the case that, for <i>every</i> such environment, there is <i>some</i> way to choose $f$ such that the agent is perfectly rational?
