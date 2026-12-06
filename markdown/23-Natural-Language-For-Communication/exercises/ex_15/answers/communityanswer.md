Two features are needed: the number of the noun ($sg$ or $pl$), on which the article and the presence of an article depend, and the initial sound of the word that follows the article ($vow$ for a vowel sound, $cons$ for a consonant), which chooses between "a" and "an". In the rules for $NP$ of $\mathcal{E}_1$, the alternatives $Noun$ and $Article\ Noun$ become

$$\begin{aligned}
NP(c, pl) &\rightarrow Noun(pl, s) \\
NP(c, num) &\rightarrow Article(num, s)\ Noun(num, s)
\end{aligned}$$

(the first argument $c$ is the case, as in $\mathcal{E}_1$), so that a singular noun can only be used with an article, and the article must agree with the noun in number and in initial sound. The lexicon then says, for each word, which values it accepts:

$$\begin{aligned}
Article(sg, cons) &\rightarrow \textbf{a} \qquad Article(sg, vow) \rightarrow \textbf{an} \qquad Article(num, s) \rightarrow \textbf{the} \\
Noun(sg, vow) &\rightarrow \textbf{agent} \qquad Noun(pl, vow) \rightarrow \textbf{agents} \\
Noun(sg, cons) &\rightarrow \textbf{wumpus} \mid \textbf{pit} \mid \ldots \qquad Noun(pl, cons) \rightarrow \textbf{wumpuses} \mid \textbf{pits} \mid \ldots
\end{aligned}$$

where "the" accepts any number and any sound (a variable in a lexical rule matches every value). With these rules "agents", "the agents", "the agent", "an agent" and "a pit" are $NP$s; "agent" is not, since a bare $Noun$ must be plural, and neither are "an agents", where $Article(sg, vow)$ does not agree in number with $Noun(pl, vow)$, "a agent" and "an pit", where the article and the noun disagree in sound. A plural article such as "some" would be $Article(pl, s) \rightarrow \textbf{some}$. Note that the sound feature is, more precisely, that of the word right after the article: in "an old agent" it is the adjective that has to agree, so in a grammar with adjectives the feature has to be passed through the adjective rules as well.
