**1.** $\exists x \ \mathit{Parent}(\mathit{Joan}, x) \land \mathit{Female}(x)$.

**2.** $\exists^1 x \ \mathit{Parent}(\mathit{Joan}, x) \land \mathit{Female}(x)$, which without the abbreviation is

$$\exists x \ \mathit{Parent}(\mathit{Joan}, x) \land \mathit{Female}(x) \land \forall y \ (\mathit{Parent}(\mathit{Joan}, y) \land \mathit{Female}(y) \Rightarrow y = x) .$$

**3.** $\exists x \ \mathit{Parent}(\mathit{Joan}, x) \land \mathit{Female}(x) \land \forall y \ (\mathit{Parent}(\mathit{Joan}, y) \Rightarrow y = x)$.

(Equivalently, $\exists^1 x \ \mathit{Parent}(\mathit{Joan}, x)$ and $\forall x \ \mathit{Parent}(\mathit{Joan}, x) \Rightarrow \mathit{Female}(x)$.)

**4.** $\exists^1 c \ \mathit{Parent}(\mathit{Joan}, c) \land \mathit{Parent}(\mathit{Kevin}, c)$.

**5.** $(\exists c \ \mathit{Parent}(\mathit{Joan}, c) \land \mathit{Parent}(\mathit{Kevin}, c)) \land \forall c, p \ (\mathit{Parent}(\mathit{Joan}, c) \land \mathit{Parent}(p, c) \Rightarrow p = \mathit{Joan} \lor p = \mathit{Kevin})$.

The second conjunct says that every child of Joan has no parents other than Joan and Kevin. If every child is known to have two parents, it can be replaced by the simpler $\forall c \ \mathit{Parent}(\mathit{Joan}, c) \Rightarrow \mathit{Parent}(\mathit{Kevin}, c)$.
