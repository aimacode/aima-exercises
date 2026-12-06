**Vocabulary.** The basic predicates are $\mathit{Parent}(p, c)$ ($p$ is a parent of $c$), $\mathit{Spouse}(x, y)$, $\mathit{Male}(x)$ and $\mathit{Female}(x)$; all the others are defined from them. All variables are universally quantified unless shown otherwise.

**Axioms.**

$$\mathit{Grandchild}(c, g) \Leftrightarrow \exists p \ \mathit{Parent}(g, p) \land \mathit{Parent}(p, c)$$

$$\mathit{Greatgrandparent}(g, c) \Leftrightarrow \exists p, q \ \mathit{Parent}(g, p) \land \mathit{Parent}(p, q) \land \mathit{Parent}(q, c)$$

$$\mathit{Ancestor}(a, x) \Leftrightarrow \mathit{Parent}(a, x) \lor \exists p \ (\mathit{Parent}(a, p) \land \mathit{Ancestor}(p, x))$$

$$\mathit{Sibling}(x, y) \Leftrightarrow x \neq y \land \exists p \ \mathit{Parent}(p, x) \land \mathit{Parent}(p, y)$$

$$\mathit{Brother}(b, x) \Leftrightarrow \mathit{Male}(b) \land \mathit{Sibling}(b, x)$$

$$\mathit{Sister}(s, x) \Leftrightarrow \mathit{Female}(s) \land \mathit{Sibling}(s, x)$$

$$\mathit{Daughter}(d, p) \Leftrightarrow \mathit{Female}(d) \land \mathit{Parent}(p, d)$$

$$\mathit{Son}(s, p) \Leftrightarrow \mathit{Male}(s) \land \mathit{Parent}(p, s)$$

$$\mathit{FirstCousin}(x, y) \Leftrightarrow \exists p, q \ \mathit{Parent}(p, x) \land \mathit{Parent}(q, y) \land \mathit{Sibling}(p, q)$$

$$\mathit{BrotherInLaw}(b, x) \Leftrightarrow \exists s \ [(\mathit{Spouse}(x, s) \land \mathit{Brother}(b, s)) \lor (\mathit{Sibling}(x, s) \land \mathit{Male}(b) \land \mathit{Spouse}(s, b))]$$

$$\mathit{SisterInLaw}(w, x) \Leftrightarrow \exists s \ [(\mathit{Spouse}(x, s) \land \mathit{Sister}(w, s)) \lor (\mathit{Sibling}(x, s) \land \mathit{Female}(w) \land \mathit{Spouse}(s, w))]$$

$$\mathit{Aunt}(a, x) \Leftrightarrow \exists p \ \mathit{Parent}(p, x) \land (\mathit{Sister}(a, p) \lor (\mathit{Female}(a) \land \exists s \ \mathit{Sibling}(s, p) \land \mathit{Spouse}(s, a)))$$

$$\mathit{Uncle}(u, x) \Leftrightarrow \exists p \ \mathit{Parent}(p, x) \land (\mathit{Brother}(u, p) \lor (\mathit{Male}(u) \land \exists s \ \mathit{Sibling}(s, p) \land \mathit{Spouse}(s, u)))$$

$$\mathit{Spouse}(x, y) \Leftrightarrow \mathit{Spouse}(y, x)$$

A brother-in-law is the brother of one's spouse or the husband of one's sibling (some also count the husband of the spouse's sister; this is a matter of definition).

**$m$th cousin $n$ times removed.** Two people are $m$th cousins if their closest common ancestors are $m+1$ generations above both of them (first cousins share grandparents, second cousins great-grandparents), and they are "$n$ times removed" if one of them is $n$ generations further down than the other. Define $\mathit{Desc}(a, x, k)$, "$x$ is a descendant of $a$ by $k$ generations":

$$\mathit{Desc}(a, x, 0) \Leftrightarrow a = x$$

$$\mathit{Desc}(a, x, k+1) \Leftrightarrow \exists p \ \mathit{Desc}(a, p, k) \land \mathit{Parent}(p, x)$$

Two siblings are the point where the two lines of descent separate, so for $m \geq 1$, $n \geq 0$:

$$\mathit{Cousin}(x, y, m, n) \Leftrightarrow \exists p, q \ \mathit{Sibling}(p, q) \land ((\mathit{Desc}(p, x, m) \land \mathit{Desc}(q, y, m+n)) \lor (\mathit{Desc}(p, x, m+n) \land \mathit{Desc}(q, y, m)))$$

With $m = 1$, $n = 0$ this gives first cousins (the parents are siblings); a first cousin once removed is, e.g., the child of one's first cousin.

**Facts of the family tree.**

- $\mathit{Spouse}$: George and Mum, Spencer and Kydd, Elizabeth and Philip, Diana and Charles, Anne and Mark, Andrew and Sarah, Edward and Sophie.
- $\mathit{Parent}(p, c)$ for $p \in \lbrace$George, Mum$\rbrace$ and $c \in \lbrace$Elizabeth, Margaret$\rbrace$; $p \in \lbrace$Spencer, Kydd$\rbrace$, $c$ = Diana; $p \in \lbrace$Elizabeth, Philip$\rbrace$ and $c \in \lbrace$Charles, Anne, Andrew, Edward$\rbrace$; $p \in \lbrace$Diana, Charles$\rbrace$ and $c \in \lbrace$William, Harry$\rbrace$; $p \in \lbrace$Anne, Mark$\rbrace$ and $c \in \lbrace$Peter, Zara$\rbrace$; $p \in \lbrace$Andrew, Sarah$\rbrace$ and $c \in \lbrace$Beatrice, Eugenie$\rbrace$; $p \in \lbrace$Edward, Sophie$\rbrace$ and $c \in \lbrace$Louise, James$\rbrace$.
- $\mathit{Male}$: George, Spencer, Philip, Charles, Mark, Andrew, Edward, William, Harry, Peter, James.
- $\mathit{Female}$: Mum, Kydd, Elizabeth, Margaret, Diana, Anne, Sarah, Sophie, Zara, Beatrice, Eugenie, Louise.
- Unique names: all the constants denote different people (needed for $x \neq y$ in $\mathit{Sibling}$).

**Queries.** With the definitions written as definite clauses, a backward-chaining system (e.g., `fol_bc_ask` in aima-python, or Prolog with a built-in inequality) returns:

- $\exists c \ \mathit{Grandchild}(c, \mathit{Elizabeth})$: William, Harry, Peter, Zara, Beatrice, Eugenie, Louise, James.
- $\exists b \ \mathit{BrotherInLaw}(b, \mathit{Diana})$: Andrew and Edward (Charles's brothers; Diana has no siblings in the tree). With the wider definition, Mark (husband of Charles's sister Anne) is added.
- $\exists g \ \mathit{Greatgrandparent}(g, \mathit{Zara})$: George and Mum (through Anne and Elizabeth; Mark's ancestors are not in the tree).
- $\exists a \ \mathit{Ancestor}(a, \mathit{Eugenie})$: Andrew, Sarah, Elizabeth, Philip, George, Mum.
