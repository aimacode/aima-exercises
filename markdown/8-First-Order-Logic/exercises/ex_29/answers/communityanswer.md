**1. Not a good translation.** The existential is used with $\Rightarrow$: $\exists y \ ([\mathit{Apt}(y) \land \mathit{In}(y, \mathit{Paris})] \Rightarrow \ldots)$ is true as soon as there is any object $y$ that is not an apartment in Paris, so the sentence says almost nothing. Corrected:

$$\forall x \ [\mathit{Apt}(x) \land \mathit{In}(x, \mathit{London})] \Rightarrow \exists y \ (\mathit{Apt}(y) \land \mathit{In}(y, \mathit{Paris}) \land \mathit{Rent}(x) \lt \mathit{Rent}(y)) .$$

**2. Not a good translation.** It never says that the apartment $x$ itself has rent below 1000 dollars: it says that there is an apartment in Paris and every Paris apartment with rent below 1000 dollars is that one, which is also true when no such apartment exists (and $x$ is expensive). Corrected:

$$\exists x \ \mathit{Apt}(x) \land \mathit{In}(x, \mathit{Paris}) \land \mathit{Rent}(x) \lt \mathit{Dollars}(1000) \land \forall y \ ([\mathit{Apt}(y) \land \mathit{In}(y, \mathit{Paris}) \land \mathit{Rent}(y) \lt \mathit{Dollars}(1000)] \Rightarrow y = x) .$$

**3. Not a good translation.** Inside the universal over $y$ the comparison is joined with $\land$ instead of $\Rightarrow$: $\forall y \ \mathit{Apt}(y) \land \mathit{In}(y, \mathit{London}) \land \ldots$ requires every object to be an apartment in London, so the antecedent is always false and the sentence is vacuously true. Corrected:

$$\forall x \ \mathit{Apt}(x) \land [\forall y \ (\mathit{Apt}(y) \land \mathit{In}(y, \mathit{London})) \Rightarrow \mathit{Rent}(x) \gt \mathit{Rent}(y)] \Rightarrow \mathit{In}(x, \mathit{Moscow}) .$$

(Such an $x$ cannot be in London itself, since its rent would have to exceed its own.)
