**a.** There are two parses: in the first, "and" joins the noun phrases "streams" and "pools"; in the second, "pools" is a verb, and "and" joins the verb phrases "swims in streams" and "pools". Using the grammar in part **b** of the answer to have at most binary branching, they are:

```
S---NP-+-Noun---Sally
       |
       |-VP-+-VP---V---swims
            |
            |-PP-+---Prep---in
                 |
                 |-NP-+---NP---Noun---streams
                      |
                      |-ANP-+---A---and
                            |
                            |---NP---Noun---pools

S---NP-+-Noun---Sally
       |
       |-VP-+-VP-+-VP---V---swims
            |    |
            |    |-PP-+---Prep---in
            |         |
            |         |---NP---Noun---streams
            |
            |-AVP-+---A---and
                  |
                  |---VP---V---pools
```

**b.** To run CYK on this sentence we first need to convert the grammar into Chomsky Normal Form. For simplicity we'll allow unary rules $X \rightarrow Y$ which CYK can be adapted to handle. This gives us the grammar:

$$\begin{array}{ll} S \rightarrow NP\ VP & \\ NP \rightarrow N & VP \rightarrow V \\ NP \rightarrow NP\ ANP & VP \rightarrow VP\ AVP \\ ANP \rightarrow A\ NP & AVP \rightarrow A\ VP \\ NP \rightarrow NP\ PP & VP \rightarrow VP\ PP \\ PP \rightarrow P\ NP & \\ N \rightarrow \textbf{Sally} \mid \textbf{pools} \mid \textbf{streams} \mid \textbf{swims} & V \rightarrow \textbf{pools} \mid \textbf{streams} \mid \textbf{swims} \\ P \rightarrow \textbf{in} & A \rightarrow \textbf{and} \end{array}$$

Running the algorithm results in the following table entries (the span of words, then the categories found for it); the spans without a category are omitted.

| span | words | categories |
|---|---|---|
| 1 | Sally | $N$, $NP$ |
| 2 | swims | $N$, $NP$, $V$, $VP$ |
| 3 | in | $P$ |
| 4 | streams | $N$, $NP$, $V$, $VP$ |
| 5 | and | $A$ |
| 6 | pools | $N$, $NP$, $V$, $VP$ |
| 1&ndash;2 | Sally swims | $S$ |
| 3&ndash;4 | in streams | $PP$ |
| 5&ndash;6 | and pools | $ANP$, $AVP$ |
| 2&ndash;4 | swims in streams | $NP$, $VP$ |
| 4&ndash;6 | streams and pools | $NP$, $VP$ |
| 1&ndash;4 | Sally swims in streams | $S$ |
| 3&ndash;6 | in streams and pools | $PP$ |
| 2&ndash;6 | swims in streams and pools | $NP$, $VP$ |
| 1&ndash;6 | Sally swims in streams and pools | $S$ |
