**a.** The three-input XOR depends on all three attributes in all branches: fixing any two of the inputs still leaves the output equal to the third input or to its negation, and therefore no branch of a tree can stop before all three attributes have been tested. A minimal tree is the complete tree of depth 3, with 7 tests and 8 leaves:

```
A = 0: B = 0: C = 0 -> 0      A = 1: B = 0: C = 0 -> 1
              C = 1 -> 1                    C = 1 -> 0
       B = 1: C = 0 -> 1             B = 1: C = 0 -> 0
              C = 1 -> 0                    C = 1 -> 1
```

The order of the attributes does not matter, since the function is symmetric.

**b.** In the tree above, the subtree reached after a prefix of tests depends only on the parity of the values seen so far. The two $C$ nodes reached with an even parity (after $A,B = 0,0$ or $1,1$) are the same test with leaves $0,1$, and the two reached with an odd parity are the same test with leaves $1,0$; likewise, the two $B$ nodes differ only in the parity of $A$. Merging the equal subtrees gives a graph with one node per (attribute, parity) pair:

```
A --0--> B_even      A --1--> B_odd
B_even --0--> C_even      B_even --1--> C_odd
B_odd  --0--> C_odd       B_odd  --1--> C_even
C_even --0--> leaf 0      C_even --1--> leaf 1
C_odd  --0--> leaf 1      C_odd  --1--> leaf 0
```

that is, 5 test nodes and 2 leaves. No smaller graph exists: after $A$ the remaining function is $B \oplus C$ or its negation, which must be kept apart (two nodes testing $B$), and the same holds after $B$ for $C$ and $\neg C$; for $n$ inputs the graph needs $2n - 1$ tests, against the $2^n - 1$ of the tree.
