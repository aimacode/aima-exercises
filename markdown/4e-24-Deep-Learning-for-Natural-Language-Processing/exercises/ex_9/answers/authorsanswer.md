The main point of this exercise is to gain experience with MT systems, not specifically to answer the four parts, but here are answers:

**a.** Rare words can be a problem. Systems that are character-based do better than strictly word-based systems at encoding things like verb endings.

**b.** The attention mechanism does consistently well on local word reordering (e.g., translating "red pencil" as "crayon rouge"), but can have difficulties, say, when the subject of a 30-word sentence appears first in the source language and last in the target language.

**c.** Some systems will encode the biases of their training corpora, for example assuming that the neutral phrase "the doctor" is translated to the masculine "el doctor" in Spanish. Other systems avoid this bias by offering two choices: "la doctora" and "el doctor."

**d.** Neural machine translation systems historically perform poorly on very long sentences. But perhaps there have been improvements by the time you do this exercise.
