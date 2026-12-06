The grammar $\mathcal{E}_1$ already carries the case of pronouns as an argument ($Sbj$ or $Obj$); I add a second argument $pn$, the person and number of a noun phrase, with values $1S, 2S, 3S, 1P, 2P, 3P$, and require the $VP$ to have the same $pn$ as its subject. In DCG notation,

$$\begin{aligned}
S &\rightarrow NP(Sbj, pn)\ VP(pn) \mid S\ Conjunction\ S \\
NP(c, pn) &\rightarrow Pronoun(c, pn) \\
NP(c, 3S) &\rightarrow Name \mid Article(sg)\ Noun(sg) \mid Digit\ Digit \\
NP(c, 3P) &\rightarrow Article(pl)\ Noun(pl) \\
NP(c, pn) &\rightarrow NP(c, pn)\ PP \mid NP(c, pn)\ RelClause \\
VP(pn) &\rightarrow Verb(pn) \mid VP(pn)\ NP(Obj, pn') \mid VP(pn)\ Adjective \mid VP(pn)\ PP \mid VP(pn)\ Adverb \\
PP &\rightarrow Preposition\ NP(Obj, pn) \\
RelClause &\rightarrow \textbf{that}\ VP(pn)
\end{aligned}$$

where the object of a verb or of a preposition has its own, unconstrained, $pn'$ (the relative clause agrees with the noun phrase it modifies: in a full grammar $RelClause$ would take $pn$ as an argument from $NP(c, pn) \rightarrow NP(c, pn)\ RelClause(pn)$). In the lexicon each word gets its features:

$$\begin{aligned}
Pronoun(Sbj, 1S) &\rightarrow \textbf{I} \qquad Pronoun(Sbj, 1P) \rightarrow \textbf{we} \qquad Pronoun(Sbj, 3S) \rightarrow \textbf{he} \mid \textbf{she} \mid \textbf{it} \\
Pronoun(Sbj, 3P) &\rightarrow \textbf{they} \qquad Pronoun(c, 2S) \rightarrow \textbf{you} \qquad Pronoun(c, 2P) \rightarrow \textbf{you} \\
Pronoun(Obj, 1S) &\rightarrow \textbf{me} \qquad Pronoun(Obj, 3S) \rightarrow \textbf{him} \mid \textbf{her} \mid \textbf{it} \qquad \ldots \\
Verb(3S) &\rightarrow \textbf{smells} \mid \textbf{shoots} \mid \textbf{is} \mid \ldots \\
Verb(pn) &\rightarrow \textbf{smell} \mid \textbf{shoot} \mid \ldots \quad \text{for } pn \ne 3S \\
Noun(sg) &\rightarrow \textbf{wumpus} \mid \textbf{pit} \mid \ldots \qquad Noun(pl) \rightarrow \textbf{wumpuses} \mid \textbf{pits} \mid \ldots \\
Article(sg) &\rightarrow \textbf{a} \mid \textbf{the} \qquad Article(pl) \rightarrow \textbf{the}
\end{aligned}$$

(the verb "be" needs three forms, $Verb(1S) \rightarrow \textbf{am}$, $Verb(3S) \rightarrow \textbf{is}$ and $Verb(pn) \rightarrow \textbf{are}$ for the remaining values). With these rules "I smell the wumpus", "it smells the pit", "they shoot it" and "he smells me" are sentences, while "I smells the wumpus" and "it smell the pit" are not, since $NP(Sbj, 1S)$ cannot be followed by $VP(3S)$ nor $NP(Sbj, 3S)$ by a $VP$ whose verb is the plain form. Note that agreement is only checked between the subject and the head verb of its $VP$: the coordination $S\ Conjunction\ S$ and the objects keep their own features, as they should.
