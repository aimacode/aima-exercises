

For each of the following sentences in English, decide if the
accompanying first-order logic sentence is a good translation. If not,
explain why not and correct it. (Some sentences may have more than one
error!)<br>

1.  No two people have the same social security number.

    $$\lnot {\exists\,x,y,n\;\;} {\mathit{Person}}(x) \land {\mathit{Person}}(y) {\:\;{\Rightarrow}\:\;}[{\mathit{HasSS}}\#(x,n) \land {\mathit{HasSS}}\#(y,n)].$$

2.  John’s social security number is the same as Mary’s.

    $${\exists\,n\;\;} {\mathit{HasSS}}\#({\mathit{John}},n) \land {\mathit{HasSS}}\#({\mathit{Mary}},n).$$

3.  Everyone’s social security number has nine digits.<br>

    $${\forall\,x,n\;\;} {\mathit{Person}}(x) {\:\;{\Rightarrow}\:\;}[{\mathit{HasSS}}\#(x,n) \land {\mathit{Digits}}(n,9)].$$

4.  Rewrite each of the above (uncorrected) sentences using a function
    symbol ${\mathit{SS}}\#$ instead of the predicate ${\mathit{HasSS}}\#$.
