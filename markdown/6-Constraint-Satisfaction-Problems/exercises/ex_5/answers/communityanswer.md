The problem is $TWO + TWO = FOUR$, with variables $F, T, U, W, R, O \in \{0,\ldots,9\}$, carries $C_1, C_2, C_3 \in \{0,1\}$, and constraints

$$O + O = R + 10 C_1, \quad C_1 + W + W = U + 10 C_2, \quad C_2 + T + T = O + 10 C_3, \quad C_3 = F,$$

plus $\textit{Alldiff}(F,T,U,W,R,O)$ and $F \ne 0$, $T \ne 0$ (no leading zeros), which are applied to the initial domains.

The column constraints are not binary, so forward checking is applied in its natural generalization: after each assignment, every constraint that contains the assigned variable removes from the domains of its unassigned variables the values that can no longer satisfy it, and *Alldiff* removes the assigned digit from the other letters. MRV ties are broken by the degree heuristic (most constraints on unassigned variables), and values are tried in least-constraining order (the value that leaves the largest total number of values in the other domains first).

1. **Choose $C_2$.** The carries have the smallest domains ($2$ values); among them $C_2$ is involved with the most unassigned variables ($C_1, W, U, T, O, C_3$). LCV prefers $C_2 = 0$. Forward checking: from the middle column $2W + C_1 \le 9$, so $W \in \{0,1,2,3,4\}$; from the left column $O = 2T - 10C_3$ is even, so $O \in \{0,2,4,6,8\}$.
2. **Choose $C_1$** (MRV: $2$ values). LCV prefers $C_1 = 0$. Now $R = 2O$ with $O \le 4$, so $O \in \{0,2,4\}$ and $R \in \{0,4,8\}$; $U = 2W$, so $U \in \{0,2,4,6,8\}$; and $2T = O + 10C_3$ gives $T \in \{1,2,5,6,7\}$.
3. **Choose $C_3$** (MRV: $2$ values). LCV puts $C_3 = 1$ first (with $C_3 = 0$, $F = C_3$ would have no value). Then $F \in \{1\}$, and $2T = O + 10$ gives $T \in \{5,6,7\}$.
4. **Choose $F$** (only $1$ value): $F = 1$. *Alldiff* removes $1$ from the other letters, so $W \in \{0,2,3,4\}$ while $U \in \{0,2,4,6,8\}$ is unchanged.
5. **Choose $T$** (MRV: $3$ values, as $R$ and $O$; the degrees are also equal, and the tie is broken by the order $F, T, U, W, R, O$). LCV tries $T = 5$ first. Then $O \in \{0\}$.
   - **Choose $O$:** $O = 0$. Then $R = 2O = 0$, but $0$ is already used by $O$: the domain of $R$ becomes empty. **Backtrack.**
6. **$T = 7$** (next value in LCV order). Then $O \in \{4\}$.
7. **Choose $O$:** $O = 4$. Forward checking: $R \in \{8\}$ from the right column, and *Alldiff* removes $4$, so $W \in \{0,2,3\}$ and $U \in \{0,2,6,8\}$ (the middle column does not contain $O$, and hence it is not checked).
8. **Choose $R$:** $R = 8$; *Alldiff* removes $8$ from $U$, so $U \in \{0,2,6\}$.
9. **Choose $U$** ($3$ values, a tie with $W$ broken in the same way). Since $C_1 = C_2 = 0$, the middle column forces $W = U/2$, and therefore both $U = 0$ (whose only partner $W = 0$ is then used by $U$) and $U = 2$ ($W = 1$ is used by $F$) leave $W$ with no value; LCV thus tries $U = 6$ first, which leaves $W \in \{3\}$.
10. **Choose $W$:** $W = 3$. All variables are assigned.

The solution is $F=1$, $T=7$, $U=6$, $W=3$, $R=8$, $O=4$ (with $C_1=0$, $C_2=0$, $C_3=1$):

$$734 + 734 = 1468.$$

Only one backtrack was needed. Other orders of the ties lead to other solutions; the puzzle has $7$ in all ($734$, $765$, $836$, $846$, $867$, $928$, $938$ for $TWO$).
