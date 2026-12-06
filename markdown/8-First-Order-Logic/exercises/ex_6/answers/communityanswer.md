A model is fixed by an interpretation of every symbol, and the choices for different symbols are independent, so the counts multiply.

- Each constant symbol denotes one of the $D$ objects: $D^c$ ways.
- A predicate symbol of arity $k$ denotes a relation, i.e., any subset of the $D^k$ tuples: $2^{D^k}$ ways, and $\left(2^{D^k}\right)^{p_k}$ for the $p_k$ predicates of arity $k$.
- A function symbol of arity $k$ maps each of the $D^k$ input tuples to one of the $D$ objects or to "no value": $(D+1)^{D^k}$ ways, and $\left((D+1)^{D^k}\right)^{f_k}$ for the $f_k$ functions of arity $k$.

The number of models with domain size $D$ is therefore

$$D^c \prod_{k=1}^{A} 2^{p_k D^k} \ (D+1)^{f_k D^k} .$$

(Counting models of every domain size from 1 to $D$ would mean summing this expression over the domain sizes; the question fixes the size at $D$.)
