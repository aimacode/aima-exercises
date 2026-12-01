**a.** For the query `P(A,[1,2,3])`, the first clause matches with `A = 1` (first solution); backtracking, the second clause reduces the query to `P(A,[2,3])`, which gives `A = 2` with the first clause and reduces to `P(A,[3])` with the second; this gives `A = 3`, and `P(A,[])` matches no clause. The proof tree is a chain:

```
P(A,[1,2,3])  --clause 1-->  A = 1
  P(A,[2,3])  --clause 1-->  A = 2
    P(A,[3])  --clause 1-->  A = 3
      P(A,[])  fails
```

so the solutions are `A = 1`, `A = 2` and `A = 3`, in this order. For the query `P(2,[1,A,3])`, the first clause fails (`2 = 1`), and the second reduces it to `P(2,[A,3])`, whose first clause succeeds with `A = 2`; the rest of the search, through `P(2,[3])` and `P(2,[])`, fails. The only solution is `A = 2`.

**b.** `P` is list membership (`member`): `P(X,L)` holds when `X` is the head of `L` or, recursively, a member of its tail.
