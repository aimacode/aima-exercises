

Consider the following toy grammar:<br>

> $\mathit{S} \;\rightarrow\; \mathit{NP}\; \mathit{VP}$<br>

> $\mathit{NP} \;\rightarrow\; \mathit{Noun}$<br>

> $\mathit{NP} \;\rightarrow\; \mathit{NP}\; \mathbf{and}\; \mathit{NP}$<br>

> $\mathit{NP} \;\rightarrow\; \mathit{NP}\; \mathit{PP}$<br>

> $\mathit{VP} \;\rightarrow\; \mathit{Verb}$<br>

> $\mathit{VP} \;\rightarrow\; \mathit{VP}\; \mathbf{and}\; \mathit{VP}$<br>

> $\mathit{VP} \;\rightarrow\; \mathit{VP}\; \mathit{PP}$<br>

> $\mathit{PP} \;\rightarrow\; \mathit{Prep}\; \mathit{NP}$<br>

> $\mathit{Noun} \;\rightarrow\; \mathbf{Sally} \mid \mathbf{pools} \mid \mathbf{streams} \mid \mathbf{swims}$<br>

> $\mathit{Prep} \;\rightarrow\; \mathbf{in}$<br>

> $\mathit{Verb} \;\rightarrow\; \mathbf{pools} \mid \mathbf{streams} \mid \mathbf{swims}$<br>

1.  Show all the parse trees in this grammar for the sentence “Sally
    swims in streams and pools.”<br>

2.  Show all the table entries that would be made by
    a (non-probabalistic) CYK parser on this sentence.<br>
