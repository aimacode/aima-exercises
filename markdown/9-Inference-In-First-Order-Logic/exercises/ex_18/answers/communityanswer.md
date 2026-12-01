**a.** For the query `P(A,[2,1,3])`, the first clause matches with `A = 2` (first solution); backtracking, the second clause reduces the query to `P(A,[1,3])`, whose first clause gives `A = 1`, and whose second clause reduces it to `P(A,[3])`, which gives `A = 3`; finally `P(A,[])` matches no clause, and the search ends. The proof tree is a chain:

```
P(A,[2,1,3])  --clause 1-->  A = 2
  P(A,[1,3])  --clause 1-->  A = 1
    P(A,[3])  --clause 1-->  A = 3
      P(A,[])  fails
```

so the solutions are `A = 2`, `A = 1` and `A = 3`, in this order. For the query `P(2,[1,A,3])`, the first clause would need `2 = 1` and fails; the second clause reduces it to `P(2,[A,3])`, whose first clause succeeds with `A = 2`; its second clause reduces it to `P(2,[3])`, which fails with the first clause (`2 = 3`) and reduces to `P(2,[])` with the second, which fails. The only solution is `A = 2`.

**b.** `P(X,L)` is list membership: `X` is an element of `L` (the predicate usually called `member`), true if `X` is the head of `L` or a member of its tail.
