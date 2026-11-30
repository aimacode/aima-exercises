**1.** $\mathit{Wrote}(\mathit{Gershwin}, \mathit{TheManILove})$.

**2.** $\lnot \mathit{Wrote}(\mathit{Gershwin}, \mathit{EleanorRigby})$.

**3.** $\mathit{Wrote}(\mathit{Gershwin}, \mathit{TheManILove}) \lor \mathit{Wrote}(\mathit{McCartney}, \mathit{TheManILove})$.

**4.** $\exists s \ \mathit{Wrote}(\mathit{Joe}, s)$.

**5.** $\exists d \ \mathit{CopyOf}(d, \mathit{Revolver}) \land \mathit{Owns}(\mathit{Joe}, d)$.

**6.** $\forall s \ \mathit{Sings}(\mathit{McCartney}, s, \mathit{Revolver}) \Rightarrow \mathit{Wrote}(\mathit{McCartney}, s)$.

**7.** $\lnot \exists p, s \ \mathit{Sings}(p, s, \mathit{Revolver}) \land \mathit{Wrote}(\mathit{Gershwin}, s)$.

**8.** $\forall s \ \mathit{Wrote}(\mathit{Gershwin}, s) \Rightarrow \exists p, a \ \mathit{Sings}(p, s, a)$.

**9.** $\exists a \ \forall s \ \mathit{Wrote}(\mathit{Joe}, s) \Rightarrow \exists p \ \mathit{Sings}(p, s, a)$.

**10.** $\exists d, a \ \mathit{CopyOf}(d, a) \land \mathit{Owns}(\mathit{Joe}, d) \land \mathit{Sings}(\mathit{BHoliday}, \mathit{TheManILove}, a)$.

**11.** $\forall a \ (\exists s \ \mathit{Sings}(\mathit{McCartney}, s, a)) \Rightarrow \exists d \ \mathit{CopyOf}(d, a) \land \mathit{Owns}(\mathit{Joe}, d)$.

Because $d$ is chosen inside the scope of $\forall a$, and each disk is a copy of one album, different albums get different disks.

**12.** $\forall a \ [(\exists s \ \mathit{Sings}(\mathit{BHoliday}, s, a)) \land \forall s \ ((\exists p \ \mathit{Sings}(p, s, a)) \Rightarrow \mathit{Sings}(\mathit{BHoliday}, s, a))] \Rightarrow \exists d \ \mathit{CopyOf}(d, a) \land \mathit{Owns}(\mathit{Joe}, d)$.

The first conjunct of the antecedent excludes objects with no songs at all (the vocabulary has no $\mathit{Album}$ predicate, and without it the sentence would require Joe to own a copy of every song-less object). The second says that every song on $a$ is sung by Billie Holiday; it allows duets. To require that she is the only singer, use $\forall p, s \ \mathit{Sings}(p, s, a) \Rightarrow p = \mathit{BHoliday}$ instead.
