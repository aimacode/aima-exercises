**a.** A term is simplified when it is primitive, or when its arguments are simplified and no rewrite rule applies to it. The definition rewrites the arguments first (innermost first), then tries the rules on the result, and simplifies again whatever a rule produces:

```prolog
simplify(X, X) :- primitive(X).
simplify(X, Y) :- X =.. [Op | Args], Args \= [],
                  maplist(simplify, Args, SArgs),
                  Z =.. [Op | SArgs],
                  ( rewrite(Z, W) -> simplify(W, Y) ; Y = Z ).
primitive(X) :- atomic(X).
```

This terminates if the rewrite rules make terms "smaller" in some well-founded order (each rule here has a right-hand side simpler than its left-hand side).

**b.** Some rules for arithmetic:

```prolog
rewrite(X+0, X).      rewrite(0+X, X).      rewrite(X-0, X).
rewrite(X*1, X).      rewrite(1*X, X).      rewrite(X*0, 0).    rewrite(0*X, 0).
rewrite(X/1, X).      rewrite(X^1, X).      rewrite(X^0, 1).    rewrite(X-X, 0).
rewrite(-(-X), X).    rewrite(X-(-Y), X+Y).
rewrite(X+Y, Z) :- number(X), number(Y), Z is X+Y.
rewrite(X-Y, Z) :- number(X), number(Y), Z is X-Y.
rewrite(X*Y, Z) :- number(X), number(Y), Z is X*Y.
```

For instance, `simplify((x+0)*1 + 0*y, S)` gives `S = x`, `simplify(x-(-x), S)` gives `S = x+x`, and `simplify(2*3 + x^1, S)` gives `S = 6+x`.

**c.** The rules for differentiation, with `d(F, X, D)` meaning that `D` is the derivative of `F` w.r.t. `X`, follow the usual definitions; the result is then simplified with the rules of (b):

```prolog
d(X, X, 1).
d(C, X, 0) :- atomic(C), C \= X.
d(U+V, X, DU+DV) :- d(U, X, DU), d(V, X, DV).
d(U-V, X, DU-DV) :- d(U, X, DU), d(V, X, DV).
d(-U, X, -DU) :- d(U, X, DU).
d(U*V, X, DU*V + U*DV) :- d(U, X, DU), d(V, X, DV).
d(U/V, X, (DU*V - U*DV)/(V^2)) :- d(U, X, DU), d(V, X, DV).
d(U^N, X, N*U^(N-1)*DU) :- number(N), d(U, X, DU).
d(U^V, X, V*U^(V-1)*DU + U^V*log(U)*DV) :- d(U, X, DU), d(V, X, DV).
d(log(U), X, DU/U) :- d(U, X, DU).
derivative(F, X, S) :- d(F, X, D), simplify(D, S).
```

For instance, `derivative(x*x - x, x, S)` gives `S = x+x-1` (that is, $2x - 1$), `derivative(x^3 + 2*x, x, S)` gives $3x^2 + 2$, and `derivative(x^x, x, S)` gives $x \cdot x^{x-1} + x^x \log x$. The `d` function of aima-python implements the same rules on its `Expr` terms, and returns $2x - 1$, $3x^2 + 2$ and $x \cdot x^{x-1} + x^x \log x$ for these three functions, and $2x / x^2$ for $\log(x \cdot x)$; the last one shows the limit of such a simplifier, which does not cancel common factors unless a rule for it is given.
