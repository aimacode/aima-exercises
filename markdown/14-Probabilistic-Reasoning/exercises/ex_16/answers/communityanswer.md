The network has arcs $B\rightarrow I$, $M\rightarrow I$, $B\rightarrow G$, $I\rightarrow G$, $M\rightarrow G$, $G\rightarrow J$, with $P(b)=0.9$, $P(m)=0.1$, $P(i \mid B,M)$ equal to 0.9, 0.5, 0.5, 0.1 for $(t,t),(t,f),(f,t),(f,f)$, $P(g \mid B,I,M)$ equal to 0.9, 0.8, 0, 0, 0.2, 0.1, 0, 0 for $(B,I,M)=(t,t,t),(t,t,f),(t,f,t),(t,f,f),(f,t,t),(f,t,f),(f,f,t),(f,f,f)$, and $P(j \mid g)=0.9$, $P(j \mid \lnot g)=0$.

**a.** (i) No. $B$ and $M$ are independent, but $I$ is a child of both, so $\mathbf{P}(B,I,M)=\mathbf{P}(B)\mathbf{P}(M)\mathbf{P}(I \mid B,M)$, which does not factor as stated.
(ii) Yes. $I$ is a non-descendant of $J$, and $J$ is independent of its non-descendants given its parent $G$.
(iii) Yes. The Markov blanket of $M$ is $\{I, G, B\}$ (its children and their other parents), and $M$ is independent of $J$ given it.

**b.**

$$P(b,i,\lnot m,g,j) = P(b)P(\lnot m)P(i \mid b,\lnot m)P(g \mid b,i,\lnot m)P(j \mid g) = 0.9\times0.9\times0.5\times0.8\times0.9 = 0.2916.$$

**c.** $J$ depends on $B,I,M$ only through $G$:

$$P(j \mid b,i,m) = P(j \mid g)P(g \mid b,i,m) + P(j \mid \lnot g)P(\lnot g \mid b,i,m) = 0.9\times0.9 + 0\times0.1 = 0.81.$$

**d.** In the table of $G$, every row with $I=false$ has $P(g)=0$: someone who has not been indicted cannot be found guilty, whatever the values of $B$ and $M$. So $G$ is independent of $B$ and $M$ given $I=false$. When $I=true$, $G$ depends on both $B$ and $M$, so there are no further context-specific independences for $G$; the tables of $I$ and $J$ have none either (that $J$ is certainly false when $G$ is false is a deterministic value, not an independence from another parent, since $G$ is its only parent).

**e.** A pardon is granted to someone who has been found guilty (in this model; pardons before trial exist, but are rare), and it is more likely when the prosecution looks politically motivated, since that is the usual justification. It prevents jail. So I add a node $P$ to the network of the figure with the new arcs $G\rightarrow P$, $M\rightarrow P$, $P\rightarrow J$ (so $J$ now has parents $G$ and $P$). The CPT of $P$ has $P(p \mid \lnot g, \cdot)=0$, and the new CPT of $J$ has $P(j \mid g, p)=0$ and keeps $P(j \mid g,\lnot p)=0.9$, $P(j \mid \lnot g, \cdot)=0$.
