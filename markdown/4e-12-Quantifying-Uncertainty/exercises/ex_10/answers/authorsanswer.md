**a.** Not possible.

**b.** $\frac{\mathbf{P}(A)~\mathbf{P}(B \,|\, A)~\mathbf{P}(C \,|\, A, B)}{\sum_b \mathbf{P}(A)~\mathbf{P}(B \,|\, A)~\mathbf{P}(C \,|\, A, B)}$

**c.** $\sum_a \mathbf{P}(A \,|\, B)~\mathbf{P}(C \,|\, A)$

**d.** Possible, and the independence assumption is not even needed. For each $c$, $\mathbf{P}(c \,|\, A, B)/\mathbf{P}(A \,|\, B, c) = \mathbf{P}(B, c)/\mathbf{P}(A, B)$, so summing over $c$ gives $1/\mathbf{P}(A \,|\, B)$, and

$$\mathbf{P}(A, B, C) = \mathbf{P}(C \,|\, A, B)~\mathbf{P}(A \,|\, B)~\mathbf{P}(B) = \frac{\mathbf{P}(C \,|\, A, B)~\mathbf{P}(B)}{\sum_c \mathbf{P}(c \,|\, A, B)/\mathbf{P}(A \,|\, B, c)}$$

(for a distribution with no zero entries).
