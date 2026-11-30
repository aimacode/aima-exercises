**1.** $\mathit{Occupation}(\mathit{Emily}, \mathit{Surgeon}) \lor \mathit{Occupation}(\mathit{Emily}, \mathit{Lawyer})$.

If "either ... or" is meant as exclusive, add $\lnot(\mathit{Occupation}(\mathit{Emily}, \mathit{Surgeon}) \land \mathit{Occupation}(\mathit{Emily}, \mathit{Lawyer}))$.

**2.** $\mathit{Occupation}(\mathit{Joe}, \mathit{Actor}) \land \exists o \ (o \neq \mathit{Actor} \land \mathit{Occupation}(\mathit{Joe}, o))$.

**3.** $\forall p \ \mathit{Occupation}(p, \mathit{Surgeon}) \Rightarrow \mathit{Occupation}(p, \mathit{Doctor})$.

**4.** $\lnot \exists p \ \mathit{Customer}(\mathit{Joe}, p) \land \mathit{Occupation}(p, \mathit{Lawyer})$.

**5.** $\exists p \ \mathit{Boss}(p, \mathit{Emily}) \land \mathit{Occupation}(p, \mathit{Lawyer})$.

**6.** $\exists p \ \mathit{Occupation}(p, \mathit{Lawyer}) \land \forall q \ (\mathit{Customer}(q, p) \Rightarrow \mathit{Occupation}(q, \mathit{Doctor}))$.

**7.** $\forall p \ \mathit{Occupation}(p, \mathit{Surgeon}) \Rightarrow \exists q \ (\mathit{Occupation}(q, \mathit{Lawyer}) \land \mathit{Customer}(p, q))$.
