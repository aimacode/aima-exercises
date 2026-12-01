**a.** The subject can only be $NP \rightarrow Noun \rightarrow \textbf{Sally}$, since no rule makes an $NP$ of "Sally swims", and "swims" must then be the $Verb$ that starts the $VP$. The two trees differ in where "and" coordinates: in the first one "streams and pools" is a coordinated $NP$ inside the $PP$; in the second one "pools" is a verb, and the $VP$ "swims in streams" is coordinated with the $VP$ "pools". In bracket notation,
```
[S [NP [Noun Sally]]
   [VP [VP [Verb swims]]
       [PP [Prep in] [NP [NP [Noun streams]] and [NP [Noun pools]]]]]]

[S [NP [Noun Sally]]
   [VP [VP [VP [Verb swims]] [PP [Prep in] [NP [Noun streams]]]]
       and
       [VP [Verb pools]]]]
```
No other tree exists: "in" needs an $NP$ after it, so "streams" cannot be a verb, and "and" can only coordinate two $NP$s inside the $PP$ or two $VP$s after it ("Sally" cannot be coordinated with anything, being the first word), which gives exactly these two cases.

**b.** CYK needs a grammar in Chomsky Normal Form, and we use the one obtained with the steps of exercise 23.10: the word "and" becomes the category $And$, the unit rules $NP \rightarrow Noun$ and $VP \rightarrow Verb$ are replaced by lexical rules for $NP$ and $VP$, and the ternary rules are split with $NP \rightarrow NP\ AndNP$, $AndNP \rightarrow And\ NP$, and the same for $VP$ with $AndVP$. Numbering the words from 0 to 5, the parser makes the following 22 entries (span of words, then the categories found for it), shortest spans first:

| span | words | categories |
|---|---|---|
| 0 | Sally | $NP$ |
| 1 | swims | $NP$, $VP$ |
| 2 | in | $Prep$ |
| 3 | streams | $NP$, $VP$ |
| 4 | and | $And$ |
| 5 | pools | $NP$, $VP$ |
| 0–1 | Sally swims | $S$ |
| 2–3 | in streams | $PP$ |
| 4–5 | and pools | $AndNP$, $AndVP$ |
| 1–3 | swims in streams | $NP$, $VP$ |
| 3–5 | streams and pools | $NP$, $VP$ |
| 0–3 | Sally swims in streams | $S$ |
| 2–5 | in streams and pools | $PP$ |
| 1–5 | swims in streams and pools | $NP$, $VP$ |
| 0–5 | Sally swims in streams and pools | $S$ |

Some entries are not used by any complete parse, e.g., $S$ for "Sally swims" and $NP$ for "swims in streams" (with "swims" read as a noun); this is the price of the bottom-up strategy of CYK, which builds every constituent the grammar allows on each span, whether or not it fits in a sentence.
