**a.** The lattice of $Employs(Mother(John), Father(Richard))$ is obtained by choosing independently, for each argument, one of three levels of generality: the argument itself, the function applied to a variable, or a variable. It has therefore $3 \times 3 = 9$ nodes; the top is $Employs(x, y)$, the bottom is the sentence itself, and each node lies below the nodes obtained by generalizing one of its arguments:

- $Employs(x, y)$;
- $Employs(Mother(x), y)$, $Employs(x, Father(y))$;
- $Employs(Mother(John), y)$, $Employs(Mother(x), Father(y))$, $Employs(x, Father(Richard))$;
- $Employs(Mother(John), Father(y))$, $Employs(Mother(x), Father(Richard))$;
- $Employs(Mother(John), Father(Richard))$.

(Each line lists the nodes at the same distance from the top; e.g., $Employs(Mother(x), Father(y))$ lies below $Employs(Mother(x), y)$ and $Employs(x, Father(y))$.)

**b.** The sentence $Employs(IBM, y)$ unifies with a query when the first argument of the query is $IBM$ or a variable, whatever its second argument; besides the generalizations $Employs(x, y)$ and $Employs(IBM, y)$, the queries in which the same variable occurs twice must be included, since $Employs(x, x)$ unifies with the sentence (with $\{x/IBM, y/IBM\}$), and so does its instance $Employs(IBM, IBM)$. The lattice has $Employs(x, y)$ at the top, $Employs(IBM, y)$ and $Employs(x, x)$ below it, and $Employs(IBM, IBM)$ at the bottom, below both.

**c.** When the stored sentences contain variables, FETCH cannot simply look up the query under one key, since a variable of a stored sentence can match any term of the query, and a variable of the query can match any term of a stored sentence. One way to handle this is to treat the variables in the keys as wildcards: a sentence is stored with its variables replaced by a special symbol, and FETCH retrieves the sentences whose key matches the query position by position, a variable on either side matching anything. An index organized as a tree over the argument positions (e.g., a discrimination tree) avoids scanning all the keys, and the candidates it returns are then unified with the query, which also checks the repeated variables. For the query $Employs(x, Father(x))$, the index returns both sentences: $Employs(Mother(John), Father(Richard))$, since the variable $x$ matches $Mother(John)$ and $Father(\cdot)$ matches $Father(Richard)$, and $Employs(IBM, y)$, since $x$ matches $IBM$ and $y$ matches anything. Unification then rejects the first, since $x$ would have to be both $Mother(John)$ and $Richard$, and accepts the second with $\{x/IBM, y/Father(IBM)\}$.
