

Consider the following PCFG for simple verb phrases:<br>

> $0.1: \mathit{VP} \;\rightarrow\; \mathit{Verb}$<br>

> $0.2: \mathit{VP} \;\rightarrow\; \mathit{Copula}\ \mathit{Adjective}$<br>

> $0.5: \mathit{VP} \;\rightarrow\; \mathit{Verb}\ \mathit{the}\ \mathit{Noun}$<br>

> $0.2: \mathit{VP} \;\rightarrow\; \mathit{VP}\ \mathit{Adverb}$<br>

> $0.5: \mathit{Verb} \;\rightarrow\; \mathit{is}$<br>

> $0.5: \mathit{Verb} \;\rightarrow\; \mathit{shoots}$<br>

> $0.8: \mathit{Copula} \;\rightarrow\; \mathit{is}$<br>

> $0.2: \mathit{Copula} \;\rightarrow\; \mathit{seems}$<br>

> $0.5: \mathit{Adjective} \;\rightarrow\; \mathbf{unwell}$<br>

> $0.5: \mathit{Adjective} \;\rightarrow\; \mathbf{well}$<br>

> $0.5: \mathit{Adverb} \;\rightarrow\; \mathbf{well}$<br>

> $0.5: \mathit{Adverb} \;\rightarrow\; \mathbf{badly}$<br>

> $0.6: \mathit{Noun} \;\rightarrow\; \mathbf{duck}$<br>

> $0.4: \mathit{Noun} \;\rightarrow\; \mathbf{well}$<br>

1.  Which of the following have a nonzero probability as a VP? (i)
    shoots the duck well well well&emsp;(ii) seems the well well&emsp;(iii) shoots
    the unwell well badly<br>

2.  What is the probability of generating “is well well”?<br>

3.  What types of ambiguity are exhibited by the phrase in (b)?<br>

4.  Given any PCFG, is it possible to calculate the probability that the
    PCFG generates a string of exactly 10 words?<br>
