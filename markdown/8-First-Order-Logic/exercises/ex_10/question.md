

This exercise uses the function ${\mathit{MapColor}}$ and predicates
${\mathit{In}}(x,y)$, ${\mathit{Borders}}(x,y)$, and ${\mathit{Country}}(x)$, whose arguments
are geographical regions, along with constant symbols for various
regions. In each of the following we give an English sentence and a
number of candidate logical expressions. For each of the logical
expressions, state whether it (1) correctly expresses the English
sentence; (2) is syntactically invalid and therefore meaningless; or (3)
is syntactically valid but does not express the meaning of the English
sentence.<br>

1.  Paris and Marseilles are both in France.<br>

    1.  ${\mathit{In}}({\mathit{Paris}} \land {\mathit{Marseilles}}, {\mathit{France}})$.<br>

    2.  ${\mathit{In}}({\mathit{Paris}},{\mathit{France}}) \land {\mathit{In}}({\mathit{Marseilles}},{\mathit{France}})$.<br>

    3.  ${\mathit{In}}({\mathit{Paris}},{\mathit{France}}) \lor {\mathit{In}}({\mathit{Marseilles}},{\mathit{France}})$.<br>

2.  There is a country that borders both Iraq and Pakistan.<br>

    1.  ${\exists\,c\;\;}$
        ${\mathit{Country}}(c) \land {\mathit{Border}}(c,{\mathit{Iraq}}) \land {\mathit{Border}}(c,{\mathit{Pakistan}})$.<br>

    2.  ${\exists\,c\;\;}$
        ${\mathit{Country}}(c) {\:\;{\Rightarrow}\:\;}[{\mathit{Border}}(c,{\mathit{Iraq}}) \land {\mathit{Border}}(c,{\mathit{Pakistan}})]$.<br>

    3.  $[{\exists\,c\;\;}$
        ${\mathit{Country}}(c)] {\:\;{\Rightarrow}\:\;}[{\mathit{Border}}(c,{\mathit{Iraq}}) \land {\mathit{Border}}(c,{\mathit{Pakistan}})]$.<br>

    4.  ${\exists\,c\;\;}$
        ${\mathit{Border}}({\mathit{Country}}(c),{\mathit{Iraq}} \land {\mathit{Pakistan}})$.<br>

3.  All countries that border Ecuador are in South America.<br>

    1.  ${\forall\,c\;\;}  Country(c) \land {\mathit{Border}}(c,{\mathit{Ecuador}}) {\:\;{\Rightarrow}\:\;}{\mathit{In}}(c,{\mathit{SouthAmerica}})$.<br>

    2.  ${\forall\,c\;\;}  {\mathit{Country}}(c) {\:\;{\Rightarrow}\:\;}[{\mathit{Border}}(c,{\mathit{Ecuador}}) {\:\;{\Rightarrow}\:\;}{\mathit{In}}(c,{\mathit{SouthAmerica}})]$.<br>

    3.  ${\forall\,c\;\;}  [{\mathit{Country}}(c) {\:\;{\Rightarrow}\:\;}{\mathit{Border}}(c,{\mathit{Ecuador}})] {\:\;{\Rightarrow}\:\;}{\mathit{In}}(c,{\mathit{SouthAmerica}})$.<br>

    4.  ${\forall\,c\;\;}  Country(c) \land {\mathit{Border}}(c,{\mathit{Ecuador}}) \land {\mathit{In}}(c,{\mathit{SouthAmerica}})$.<br>

4.  No region in South America borders any region in Europe.<br>

    1.  $\lnot [{\exists\,c,d\;\;}  {\mathit{In}}(c,{\mathit{SouthAmerica}}) \land {\mathit{In}}(d,{\mathit{Europe}}) \land {\mathit{Borders}}(c,d)]$.<br>

    2.  ${\forall\,c,d\;\;}  [{\mathit{In}}(c,{\mathit{SouthAmerica}}) \land {\mathit{In}}(d,{\mathit{Europe}})] {\:\;{\Rightarrow}\:\;}\lnot {\mathit{Borders}}(c,d)]$.<br>

    3.  $\lnot {\forall\,c\;\;}  {\mathit{In}}(c,{\mathit{SouthAmerica}}) {\:\;{\Rightarrow}\:\;}{\exists\,d\;\;} {\mathit{In}}(d,{\mathit{Europe}}) \land
        \lnot {\mathit{Borders}}(c,d)$.

    4.  ${\forall\,c\;\;} {\mathit{In}}(c,{\mathit{SouthAmerica}}) {\:\;{\Rightarrow}\:\;}{\forall\,d\;\;} {\mathit{In}}(d,{\mathit{Europe}}) {\:\;{\Rightarrow}\:\;}\lnot {\mathit{Borders}}(c,d)$.<br>

5.  No two adjacent countries have the same map color.<br>

    1.  ${\forall\,x,y\;\;} \lnot {\mathit{Country}}(x) \lor \lnot {\mathit{Country}}(y) \lor \lnot {\mathit{Borders}}(x,y) \lor {}$\
        $\lnot ({\mathit{MapColor}}(x) = {\mathit{MapColor}}(y))$.<br>

    2.  ${\forall\,x,y\;\;} ({\mathit{Country}}(x) \land {\mathit{Country}}(y) \land {\mathit{Borders}}(x,y) \land \lnot(x=y)) {\:\;{\Rightarrow}\:\;}{}$\
        $\lnot ({\mathit{MapColor}}(x) = {\mathit{MapColor}}(y))$.<br>

    3.  ${\forall\,x,y\;\;} {\mathit{Country}}(x) \land {\mathit{Country}}(y) \land {\mathit{Borders}}(x,y) \land {}$\
        $\lnot ({\mathit{MapColor}}(x) = {\mathit{MapColor}}(y))$.<br>

    4.  ${\forall\,x,y\;\;} ({\mathit{Country}}(x) \land {\mathit{Country}}(y) \land {\mathit{Borders}}(x,y) ) {\:\;{\Rightarrow}\:\;}{\mathit{MapColor}}(x\neq y)$.
<br>
