**a.** &emsp;(i) The largest factor made during variable elimination for $N$ is $f(B,C,D,E,G)$ after eliminating $A$. It has $2^5= 32$ entries.

&emsp;(ii) The largest factor made during variable elimination for $N'$ is $f(G,H,+f)$ after eliminating $E$. It has $2^2= 4$ entries.

**b.** &emsp;(i) The largest factor made during variable elimination with the $A = a$ instantiation is $f(G,H,+f)$ as in $N'$ in the previous question.

&emsp;(ii) For a selected instantiation set of $k$ binary variables, there are $2^k$ total instantiations of these variables.

**c.** &emsp;(i) The last factor from variable elimination for $P(H \,|\, +f)$ with $A = +a$ is $P( H, +a, +f)$. At the end of variable elimination, the last factor is equal to the equivalent entries of the joint distribution with the eliminated variables summed out and the selected values of the evidence variables.

&emsp;(ii) $P(+h \,|\, +f) = \frac{I_+(+h) + I_-(+h)}{\sum_h (I_+(h) + I_-(h))}$. The last factors are the entries from the corresponding joint $I_+(+h) = P(+h,+a,+f)$ and $I_-(+h) = P(+h,-a,+f)$ and so on. By the law of total probability $P(+h,+f) = P(+h,+a,+f) + P(+h,-a,+f)$, so the joint of the original query and evidence can be computed from the instantiated elimination factors. For the conditional $P(+h\,|\, +f)= P(+h,+f)/P(+f)$, normalize by the sum over the query $\sum_h P(h,+f) = \sum_h \sum_a P(h,a,+f) = I_+(+h) + I_-(+h) + I_+(-h) + I_-(-h)$ where the joint over the query and evidence is again computed from the law of total probability over $A$.

**d.** The time complexity of instantiated elimination is $O(n\exp(i + k))$. To carry out instantiated elimination, we have to do variable elimination $\exp(k)$ times for all the settings of the instantiation set. Each of these eliminations takes time bounded by $n\exp(i)$ as the largest factor is the most expensive to eliminate and there are $n$ variables to eliminate. If the instantiation set is not too large and the factors made by instantiated elimination are small enough this method can be exponentially faster than regular elimination. The catch is how to select the instantiation set.
