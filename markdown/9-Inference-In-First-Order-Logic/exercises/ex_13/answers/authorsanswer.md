Surprisingly, the hard part to represent is "who is that man." We want to ask "what relationship does that man have to some known person," but if we represent relations with predicates (e.g., $Parent(x,y)$) then we cannot make the relationship be a variable in first-order logic. So instead we need to reify relationships. We will use $Rel(r,x,y)$ to say that the family relationship $r$ holds between people $x$ and $y$. Let $Me$ denote me and $MrX$ denote "that man." We will also need the Skolem constants $FM$ for the father of $Me$ and $FX$ for the father of $MrX$. The facts of the case (put into implicative normal form) are:

$$\begin{array}{lll} (1)\; Rel(Sibling,Me,x) \Rightarrow False \\ (2)\; Male(MrX) \\ (3)\; Rel(Father,FX,MrX) \\ (4)\; Rel(Father,FM,Me) \\ (5)\; Rel(Son,FX,FM) \\ \end{array}$$

We want to be able to show that $Me$ is the only son of my father, and therefore that $Me$ is father of $MrX$, who is male, and therefore that "that man" is my son. The relevant definitions from the family domain are:

$$\begin{array}{lll} (6)\; Rel(Parent,x,y) \land Male(x) \Leftrightarrow Rel(Father,x,y) \\ (7)\; Rel(Son,x,y) \Leftrightarrow Rel(Parent,y,x) \land Male(x) \\ (8)\; Rel(Sibling,x,y) \Leftrightarrow x \neq y \land \exists\,p\; Rel(Parent,p,x) \land Rel(Parent,p,y)\\ (9)\; Rel(Father,x_1,y) \land Rel(Father,x_2,y) \Rightarrow x_1 = x_2 \\ \end{array}$$

and the query we want is:

$$\begin{array}{lll} (Q)\; Rel(r,MrX,y) \end{array}$$

We want to be able to get back the answer $\{r/Son, y/Me\}$. Translating 1-9 and $Q$ into INF (and negating $Q$ and including the definition of $\neq$) we get:

$$\begin{array}{lll} (6a)\; Rel(Parent,x,y) \land Male(x) \Rightarrow Rel(Father,x,y) \\ (6b)\; Rel(Father,x,y) \Rightarrow Male(x) \\ (6c)\; Rel(Father,x,y) \Rightarrow Rel(Parent,x,y) \\ (7a)\; Rel(Son,x,y) \Rightarrow Rel(Parent,y,x) \\ (7b)\; Rel(Son,x,y) \Rightarrow Male(x) \\ (7c)\; Rel(Parent,y,x) \land Male(x) \Rightarrow Rel(Son,x,y) \\ (8a)\; Rel(Sibling,x,y) \Rightarrow x \neq y \\ (8b)\; Rel(Sibling,x,y) \Rightarrow Rel(Parent,P(x,y),x) \\ (8c)\; Rel(Sibling,x,y) \Rightarrow Rel(Parent,P(x,y),y) \\ (8d)\; Rel(Parent,P(x,y),x) \land Rel(Parent,P(x,y),y) \land x \neq y 	\Rightarrow Rel(Sibling,x,y) \\ (9)\; Rel(Father,x_1,y) \land Rel(Father,x_2,y) \Rightarrow x_1 = x_2 \\ (N)\; True \Rightarrow x = y \lor x \neq y \\ (N')\; x = y \land x \neq y \Rightarrow False \\ (Q')\; Rel(r,MrX,y) \Rightarrow False \end{array}$$

Note that (N) is non-Horn, so we will need resolution to be sure of getting a solution. It turns out we also need demodulation to deal with equality. The following lists the steps of the proof, with the resolvents of each step in parentheses:

$$\begin{array}{lll} (10)\; Rel(Parent,FM,Me)	& (4, 6c) \\ (11)\; Rel(Parent,FM,FX)	& (5, 7a) \\ (12)\; Rel(Parent,FM,y) \land Me \neq y \Rightarrow Rel(Sibling,Me,y) & (10, 8d)\\ (13)\; Rel(Parent,FM,y) \land Me \neq y \Rightarrow False		& (12, 1) \\ (14)\; Me \neq FX \Rightarrow False	& (13, 11) \\ (15)\; Me = FX			& (14, N) \\ (16)\; Rel(Father,Me,MrX)	& (15, 3, demodulation) \\ (17)\; Rel(Parent,Me,MrX)	& (16, 6c) \\ (18)\; Rel(Son,MrX,Me)		& (17, 2, 7c) \\ (19)\; False\; \{r/Son, y/Me\}	& (18, Q') \end{array}$$
