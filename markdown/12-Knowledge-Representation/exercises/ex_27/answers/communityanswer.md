An unboxed link attached to a category states a property of the category *itself*, as an object, while a singly boxed link states a property of each of its members. Properties of the category as a whole are common, and an inheritance algorithm that applied them to the members would derive false conclusions, e.g.:

- $\mathit{Persons} \xrightarrow{\mathit{SubsetOf}} \mathit{Mammals}$ is an unboxed link from a category; applied to the members it would make $\mathit{Mary}$, a member of $\mathit{Persons}$, a subset of $\mathit{Mammals}$;
- a link $\mathit{Persons} \xrightarrow{\mathit{Population}} 8 \times 10^{9}$ (or $\mathit{Count}$) would give each person a population of eight billion;
- a link $\mathit{Dodos} \xrightarrow{\mathit{Status}} \mathit{Extinct}$ would make each individual dodo extinct, although extinction is a property of species (an individual dodo is dead, which is a different property);
- a link $\mathit{Cars} \xrightarrow{\mathit{InventedBy}} \mathit{KarlBenz}$, or $\mathit{Mammals} \xrightarrow{\mathit{NumberOfSpecies}} 6000$, would be inherited by each car and each mammal.

The two kinds of link are therefore needed whenever a category can be both a set of objects with common properties and an object with properties of its own, which is the normal situation in a semantic network that reifies categories.
