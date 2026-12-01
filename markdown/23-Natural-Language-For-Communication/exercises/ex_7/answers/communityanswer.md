Grammar (A) does not generate the sentence, while (B) and (C) generate it with one parse tree each. In (A) the adverb can only enter through $VP \rightarrow VP\ Adv\ Adv$, which needs two adverbs, and the sentence has a single one ("to the supermarket" is a $PP$, and in (A) a $PP$ is not an $Adv$). In (B) and (C), instead, $Adv \rightarrow PP$ turns "to the supermarket" into a second adverb; the trees are, in bracket notation,

```
(B) [S [NP [Pronoun someone]] [VP [Verb walked] [Vmod [Adv slowly] [Vmod [Adv [PP [Prep to] [NP [Article the] [NP [Noun supermarket]]]]]]]]]
```

```
(C) [S [NP [Pronoun someone]] [VP [Verb walked] [Adv [Adv slowly] [Adv [PP [Prep to] [NP [Article the] [NP [Noun supermarket]]]]]]]]
```

For the sentences below we add to the lexicon the pronoun "she", the verbs "slept" and "ran", the adverbs "soundly", "very", "quickly" and "quietly", the prepositions "in" and "after", the article "a" and the nouns "dog", "dogs", "park", "station", "cat", "dinner" and "garden".

Grammar (A) generates the English sentences "the dog slept in the park", "she ran very quickly to the station" and "the cat slept very soundly after dinner". It also generates the non-English sentences "dog slept in park after the dinner" (a singular count noun without article, allowed by $NP \rightarrow Noun$), "she slept soundly very in the park" (any two adverbs in any order) and "a dogs slept in the garden" (no number agreement between article and noun). It is improved by allowing bare $NP$s only for plural and mass nouns, by giving articles and nouns a number feature that must agree, and by replacing $VP\ Adv\ Adv$ with $VP \rightarrow VP\ AdvP$ and $AdvP \rightarrow Adv \mid Intensifier\ Adv$, so that "very" can only precede the adverb it modifies.

Grammar (B) generates the English sentences "the dog ran quickly after the cat", "she slept soundly in the garden" and "a cat walked in the park after dinner". It also generates the non-English sentences "the the dog slept in the park" ($NP \rightarrow Article\ NP$ can stack articles), "dog ran quickly to the station" (bare singular noun) and "she slept quickly soundly slowly in the park" (any sequence of adverbs). Besides the fixes of (A), it should replace $NP \rightarrow Article\ NP$ with $NP \rightarrow Article\ Noun$ and allow $VP \rightarrow Verb$, since "she slept." is English and (B), which requires a modifier after every verb, does not generate it.

Grammar (C) generates the English sentences "a cat slept quietly in the garden", "someone walked to the station after dinner" and "she ran to the park very quickly". It also generates the non-English sentences "a the dog slept in the park", "she ran to the station quickly quickly" (since $Adv \rightarrow Adv\ Adv$ repeats adverbs freely) and "a dogs ran quickly to the station". The fixes are those of (B), with the recursion $Adv \rightarrow Adv\ Adv$ restricted to a sequence of $PP$s after at most one adverb of manner (e.g., $VP \rightarrow Verb\ AdvP\ PPs$, with both parts optional). We remark that no fix of this kind is likely to remove all the non-English sentences: a context-free grammar of this size also generates sentences that are grammatical but meaningless, such as "the station slept soundly in the dinner", whose exclusion needs semantic knowledge.
