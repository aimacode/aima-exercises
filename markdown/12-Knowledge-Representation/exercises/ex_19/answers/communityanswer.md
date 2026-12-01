In the chapter a fluent such as $\mathit{Location}(x)$ is an object whose value changes over time, and $T(\mathit{Equals}(f, v), t)$ says that fluent $f$ has value $v$ at time $t$ (as in $T(\mathit{Equals}(\mathit{President}(\mathit{USA}), \mathit{GeorgeWashington}), \ldots)$). A fluent is fixed if it has the same value at all times, so one can define $\mathit{Fixed}$ for any fluent and obtain the location as a special case:

$$
\forall\,f\ \ \mathit{Fixed}(f) \Leftrightarrow \exists\,v\ \forall\,t\ \ T(\mathit{Equals}(f, v), t),
$$

$$
\text{in particular}\quad \forall\,x\ \ \mathit{Fixed}(\mathit{Location}(x)) \Leftrightarrow \exists\,l\ \forall\,t\ \ T(\mathit{Equals}(\mathit{Location}(x), l), t).
$$

The order of the quantifiers matters: $\forall\,t\ \exists\,l$ would be true of every object that is somewhere at every time. If objects exist only during their lifetimes, the quantifier on $t$ should be restricted to $\mathit{During}(t, \mathit{Lifetime}(x))$, since otherwise no object would have a fixed location; with this restriction, for example, a building has a fixed location and a car does not.
