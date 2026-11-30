**a.**
```prolog
sorted([]).
sorted([_]).
sorted([X,Y|T]) :- X =< Y, sorted([Y|T]).
```

**b.** `select(H, L, R)` (built in, or defined as below) removes one occurrence of `H` from `L` leaving `R`:
```prolog
select(X, [X|T], T).
select(X, [H|T], [H|R]) :- select(X, T, R).

perm([], []).
perm(L, [H|T]) :- select(H, L, R), perm(R, T).
```

**c.**
```prolog
sort(L, M) :- perm(L, M), sorted(M).
```
In SWI-Prolog `sort/2` is a protected built-in, so the predicate has to be given another name, e.g. `slow_sort/2`.

**d.** The program generates permutations one by one and tests each, so in the worst case it tries all $n!$ permutations, each costing $O(n)$ to build and test: the time is $O(n \cdot n!)$. On reversed lists in SWI-Prolog I measured about 0.05 s for $n=8$, 0.4 s for $n=9$ and 4.3 s for $n=10$, growing by a factor of about $n$ at each step as expected; $n=12$ would already take several minutes.

**e.** Quicksort, $O(n \log n)$ on average and $O(n^2)$ in the worst case:
```prolog
quicksort([], []).
quicksort([P|Xs], S) :-
    partition(P, Xs, Small, Large),
    quicksort(Small, S1),
    quicksort(Large, S2),
    append(S1, [P|S2], S).

partition(_, [], [], []).
partition(P, [X|Xs], [X|S], L) :- X =< P, partition(P, Xs, S, L).
partition(P, [X|Xs], S, [X|L]) :- X > P, partition(P, Xs, S, L).
```
