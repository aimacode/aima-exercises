

Scientific inquiry investigates the causal relation of variables; scientists study the effects of interventions. Causal networks provide a framework for such analysis by exactly specifying variables' putative relations. These networks, drawing on the work of Cinelli et al. (2021), can show us which treatments (the variable, $X$) we can expect to measure the effect of (on the variable, $Y$) when controlling for others. In particular, we're interested in whether a variable (here, $Z$) would serve as a good, bad, or neutral control over the influence of $X$ on $Y$ in an observational setting (we have not intervened, as in a randomized control trial, to $do(X)$); whether its inclusion in a regression analysis, for example, would reduce bias (close a confounding path; a good control), increase bias (open a confounding path; a bad control), or keep bias the same (neither open nor close a path; a neutral control).<br>

That is, we want to measure the effect of $X$ on $Y$. Thus, in which cases ($\mathbf{D_1}$ through $\mathbf{D_{18}}$) would keeping track of $Z$ as well tell us more (good), less (bad), or nothing (neutral) about their relation? One way to measure this is the back-door criterion: does $Z$ d-separate $X$ from $Y$? (Pearl (2000) goes more in depth on the specifics of the back-door criterion.)<br>

1.  For each of the networks in Figure 1, state whether $Z$ would serve as a good, bad, or neutral control. If a good or bad control state the reason (which confounding path was opened or closed or otherwise).<br>

2.  Now consider the networks in Figure 1 in an experimental setting, in which we $do(X)$. Is $Z$ a good, bad, or neutral control? Why?<br>

<figure id="door-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/door-figure.svg" alt="door-figure" style="max-width:100%">
  <figcaption><center><b>Figure 1: Causal networks for Exercise <a class="exerciseRef" title="" href="#">13.DOOR</a>. The grey circled nodes are observed treatments. Unmodeled variables, $U$, are shown to influence others with dotted lines.</b></center></figcaption>
</figure>
