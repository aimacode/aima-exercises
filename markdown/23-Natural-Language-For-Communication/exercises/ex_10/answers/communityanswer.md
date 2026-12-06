I start from the rules of $\mathcal{E}_0$,

$$\begin{aligned}
S &\rightarrow NP\ VP \mid S\ Conjunction\ S \\
NP &\rightarrow Pronoun \mid Name \mid Noun \mid Article\ Noun \mid Digit\ Digit \mid NP\ PP \mid NP\ RelClause \\
VP &\rightarrow Verb \mid VP\ NP \mid VP\ Adjective \mid VP\ PP \mid VP\ Adverb \\
PP &\rightarrow Preposition\ NP \\
RelClause &\rightarrow \textbf{that}\ VP
\end{aligned}$$

together with its lexicon, whose rules $Noun \rightarrow \textbf{stench} \mid \ldots$, $Verb \rightarrow \textbf{is} \mid \ldots$ and so on are already in the form $X \rightarrow word$.

**a.** $S$ is replaced by $S'$ everywhere and the rule $S \rightarrow S'$ is added:

$$S \rightarrow S' \qquad S' \rightarrow NP\ VP \mid S'\ Conjunction\ S'\ ,$$

while the other rules are unchanged.

**b.** There are no $\epsilon$ rules, and nothing changes.

**c.** The only word on a longer right-hand side is "that" in the rule for $RelClause$, which becomes

$$RelClause \rightarrow That\ VP \qquad That \rightarrow \textbf{that}\ .$$

**d.** The unit rules are $S \rightarrow S'$, $NP \rightarrow Pronoun$, $NP \rightarrow Name$, $NP \rightarrow Noun$ and $VP \rightarrow Verb$. Here $S \rightarrow S'$ is replaced by a copy of the two rules of $S'$, and the others by a lexical rule for each word of the category on their right-hand side:

$$\begin{aligned}
S &\rightarrow NP\ VP \mid S'\ Conjunction\ S' \\
NP &\rightarrow \textbf{me} \mid \textbf{you} \mid \textbf{I} \mid \textbf{it} \mid \textbf{John} \mid \textbf{Mary} \mid \textbf{Boston} \mid \textbf{Aristotle} \mid \textbf{stench} \mid \textbf{breeze} \mid \ldots \mid \textbf{east} \\
VP &\rightarrow \textbf{is} \mid \textbf{see} \mid \textbf{smell} \mid \ldots \mid \textbf{feel}
\end{aligned}$$

that is, $NP$ gets the 17 words of $Pronoun$ (4), $Name$ (4) and $Noun$ (9), and $VP$ the 12 words of $Verb$. Since $Pronoun$, $Name$ and $Verb$ then occur on no right-hand side, their rules can be dropped ($Noun$ is still needed in $NP \rightarrow Article\ Noun$).

**e.** The only right-hand sides longer than two symbols are $S'\ Conjunction\ S'$ (in the rules of both $S$ and $S'$), which share the new symbol $ConjS'$:

$$S \rightarrow S'\ ConjS' \qquad S' \rightarrow S'\ ConjS' \qquad ConjS' \rightarrow Conjunction\ S'\ .$$

The final grammar has the 15 binary rules

$$\begin{aligned}
S &\rightarrow NP\ VP \mid S'\ ConjS' \\
S' &\rightarrow NP\ VP \mid S'\ ConjS' \\
ConjS' &\rightarrow Conjunction\ S' \\
NP &\rightarrow Article\ Noun \mid Digit\ Digit \mid NP\ PP \mid NP\ RelClause \\
VP &\rightarrow VP\ NP \mid VP\ Adjective \mid VP\ PP \mid VP\ Adverb \\
PP &\rightarrow Preposition\ NP \\
RelClause &\rightarrow That\ VP
\end{aligned}$$

and the lexical rules of $NP$ (17 words), $VP$ (12 words), $That$, and of the categories $Noun$, $Adjective$, $Adverb$, $Article$, $Preposition$, $Conjunction$ and $Digit$ of the original lexicon. In this grammar the start symbol $S$ occurs on no right-hand side, and the new grammar generates the same sentences as $\mathcal{E}_0$.

I have written the rules and the lexicon (and hence the counts of 17 and 12 words) as in the version of $\mathcal{E}_0$ in aima-python, which leaves out two rules of the grammar of the book, $NP \rightarrow Article\ Adjs\ Noun$ and $Adjs \rightarrow Adjective \mid Adjective\ Adjs$. With them, step (d) replaces the unit rule $Adjs \rightarrow Adjective$ by a lexical rule $Adjs \rightarrow word$ for each adjective, and step (e) splits $NP \rightarrow Article\ Adjs\ Noun$ into $NP \rightarrow Article\ AdjsNoun$ and $AdjsNoun \rightarrow Adjs\ Noun$; since $Adjs \rightarrow Adjective\ Adjs$ is already binary, the final grammar has 18 binary rules instead of 15.
