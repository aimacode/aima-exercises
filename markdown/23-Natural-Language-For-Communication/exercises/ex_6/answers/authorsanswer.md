The purpose of this exercise is to get some experience with simple grammars, and to see how context-sensitive grammars are more complicated than context-free. One approach to writing grammars is to write down the strings of the language in an orderly fashion, and then see how a progression from one string to the next could be created by recursive application of rules. For example:

**a.** The language $a^nb^n$: the strings are $\epsilon$, $ab$, $aabb$, ... (where $\epsilon$ indicates the null string). Each member of this sequence can be derived from the previous by wrapping an $a$ at the start and a $b$ at the end. Therefore a grammar is:

$$\begin{array}{l} S \rightarrow \epsilon \\ S \rightarrow a\ S\ b \end{array}$$

**b.** The palindrome language: let's assume the alphabet is just $a$, $b$ and $c$. (In general, the size of the grammar will be proportional to the size of the alphabet. There is no way to write a context-free grammar without specifying the alphabet/lexicon.) The strings of the language include $\epsilon$, *a, b, c, aa, bb, cc, aaa, aba, aca, bab, bbb, bcb, ....* In general, a string can be formed by bracketing any previous string with two copies of any member of the alphabet. So a grammar is:

$$S \rightarrow \epsilon \mid a \mid b \mid c \mid a\ S\ a \mid b\ S\ b \mid c\ S\ c$$

**c.** The duplicate language: for the moment, assume that the alphabet is just $\{a, b\}$. (It is straightforward to extend to a larger alphabet.) The duplicate language consists of the strings $\epsilon$, $aa$, $bb$, $aaaa$, $abab$, $bbbb$, $baba$, ... Note that all strings are of even length.

One strategy for creating strings in this language is this:

- Start with markers for the front and middle of the string: we can use the nonterminal $F$ for the front and $M$ for the middle. So at this point we have the string $FM$.
- Generate items at the front of the string: generate an $a$ followed by an $A$, or a $b$ followed by a $B$. Eventually we get, say, $FaAaAbBM$. Then we no longer need the $F$ marker and can delete it, leaving $aAaAbBM$.
- Move the nonterminals $A$ and $B$ down the line until just before the $M$. We end up with $aabAABM$.
- Hop the $A$s and $B$s over the $M$, converting each to a terminal ($a$ or $b$) as we go. Then we delete the $M$, and are left with the end result: $aabaab$.

Here is a grammar to implement this strategy:

$$\begin{array}{ll} S \rightarrow F\ M & \text{(starting markers)}\\ F \rightarrow F\ a\ A & \text{(introduce symbols)}\\ F \rightarrow F\ b\ B \\ F \rightarrow \epsilon & \text{(delete the } F \text{ marker)}\\ A\ a \rightarrow a\ A & \text{(move nonterminals down to the } M\text{)}\\ A\ b \rightarrow b\ A \\ B\ a \rightarrow a\ B \\ B\ b \rightarrow b\ B \\ A\ M \rightarrow M\ a & \text{(hop over } M \text{ and convert to terminal)}\\ B\ M \rightarrow M\ b \\ M \rightarrow \epsilon & \text{(delete the } M \text{ marker)} \end{array}$$

Here is a trace of the grammar deriving $aabaab$ (the underlined symbols are those rewritten at the next step):

$$\begin{array}{l} \underline{S} \\ \underline{F}M \\ \underline{F}bBM \\ \underline{F}aAbBM \\ \underline{F}aAaAbBM \\ a\underline{Aa}AbBM \\ aaA\underline{Ab}BM \\ aa\underline{Ab}ABM \\ aabAA\underline{BM} \\ aabA\underline{AM}b \\ aab\underline{AM}ab \\ aab\underline{M}aab \\ aabaab \end{array}$$

Strictly speaking, the rules $F \rightarrow \epsilon$ and $M \rightarrow \epsilon$ make the string shorter, which a context-sensitive grammar does not allow (its right-hand sides must be at least as long as the left-hand sides; only $S \rightarrow \epsilon$ is admitted, for a start symbol that never appears on a right-hand side). A grammar of this kind can be obtained by building the markers into the symbols next to them: the last shadow generated carries the middle marker ($A_M$ or $B_M$), and the marker then becomes a marked terminal $M_a$ or $M_b$ that the shadows hop over:

$$\begin{array}{ll} S \rightarrow \epsilon \mid T \\ T \rightarrow a\ A\ T \mid b\ B\ T \mid a\ A_M \mid b\ B_M & \text{(introduce symbols)}\\ A\ a \rightarrow a\ A \quad A\ b \rightarrow b\ A \quad B\ a \rightarrow a\ B \quad B\ b \rightarrow b\ B & \text{(move nonterminals down)}\\ A_M \rightarrow M_a \quad B_M \rightarrow M_b & \text{(place the middle marker)}\\ A\ M_y \rightarrow M_a\ y \quad B\ M_y \rightarrow M_b\ y \quad (y \in \{a, b\}) & \text{(hop over the marker)}\\ M_a \rightarrow a \quad M_b \rightarrow b & \text{(delete the marker)} \end{array}$$

For example, $T \Rightarrow aAT \Rightarrow aAaAT \Rightarrow aAaAbB_M \Rightarrow^{*} aabAAB_M \Rightarrow aabAAM_b \Rightarrow aabAM_ab \Rightarrow aabM_aab \Rightarrow aabaab$. (Up to length 8, the strings this grammar generates are exactly $ww$ for $|w| \le 4$.)
