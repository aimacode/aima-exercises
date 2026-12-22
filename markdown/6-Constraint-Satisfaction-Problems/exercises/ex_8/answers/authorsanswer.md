1.  $A_1 = R$.

2.  $H = R$ conflicts with $A_1$.

3.  $H = G$.

4.  $A_4 = R$.

5.  $F_1 = R$.

6.  $A_2 = R$ conflicts with $A_1$, $A_2 = G$ conflicts with $H$, so $A_2 = B$.

7.  $F_2 = R$.

8.  $A_3 = R$ conflicts with $A_4$, $A_3 = G$ conflicts with $H$, $A_3 = B$ conflicts with $A_2$, so backtrack. Conflict set is $\{A_2,H,A_4\}$, so jump to $A_2$. Add $\{H,A_4\}$ to $A_2$'s conflict set.

9.  $A_2$ has no more values, so backtrack. Conflict set is $\{A_1, H, A_4\}$ so jump back to $A_4$. Add $\{A_1, H\}$ to $A_4$'s conflict set.

10. $A_4 = G$ conflicts with $H$, so $A_4 = B$.

11. $F_1 = R$

12. $A_2 = R$ conflicts with $A_1$, $A_2 = G$ conflicts with $H$, so $A_2 = B$.

13. $F_2 = R$

14. $A_3 = R$.

15. $T = R$ conflicts with $F_1$ and $F_2$, $T= G$ conflicts with $H$, so $T= B$.

16. Success.
