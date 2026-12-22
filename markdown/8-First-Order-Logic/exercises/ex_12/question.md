

In each of the following we give an English sentence and a number of
candidate logical expressions. For each of the logical expressions,
state whether it (1) correctly expresses the English sentence; (2) is
syntactically invalid and therefore meaningless; or (3) is syntactically
valid but does not express the meaning of the English sentence.<br>

1.  Every cat loves its mother or father.<br>

    1.  ${\forall\,x\;\;} {\mathit{Cat}}(x) {\:\;{\Rightarrow}\:\;}{\mathit{Loves}}(x,{\mathit{Mother}}(x)\lor {\mathit{Father}}(x))$.<br>

    2.  ${\forall\,x\;\;} \lnot {\mathit{Cat}}(x) \lor {\mathit{Loves}}(x,{\mathit{Mother}}(x)) \lor {\mathit{Loves}}(x,{\mathit{Father}}(x))$.<br>

    3.  ${\forall\,x\;\;} {\mathit{Cat}}(x) \land ({\mathit{Loves}}(x,{\mathit{Mother}}(x))\lor {\mathit{Loves}}(x,{\mathit{Father}}(x)))$.<br>

2.  Every dog who loves one of its brothers is happy.<br>

    1.  ${\forall\,x\;\;} {\mathit{Dog}}(x) \land (\exists y\ {\mathit{Brother}}(y,x) \land {\mathit{Loves}}(x,y)) {\:\;{\Rightarrow}\:\;}{\mathit{Happy}}(x)$.<br>

    2.  ${\forall\,x,y\;\;} {\mathit{Dog}}(x) \land {\mathit{Brother}}(y,x) \land {\mathit{Loves}}(x,y) {\:\;{\Rightarrow}\:\;}{\mathit{Happy}}(x)$.<br>

    3.  ${\forall\,x\;\;} {\mathit{Dog}}(x) \land [{\forall\,y\;\;} {\mathit{Brother}}(y,x) {\;\;{\Leftrightarrow}\;\;}{\mathit{Loves}}(x,y)] {\:\;{\Rightarrow}\:\;}{\mathit{Happy}}(x)$.<br>

3.  No dog bites a child of its owner.<br>

    1.  ${\forall\,x\;\;} {\mathit{Dog}}(x) {\:\;{\Rightarrow}\:\;}\lnot {\mathit{Bites}}(x,{\mathit{Child}}({\mathit{Owner}}(x)))$.<br>

    2.  $\lnot {\exists\,x,y\;\;} {\mathit{Dog}}(x) \land {\mathit{Child}}(y,{\mathit{Owner}}(x)) \land {\mathit{Bites}}(x,y)$.<br>

    3.  ${\forall\,x\;\;} {\mathit{Dog}}(x) {\:\;{\Rightarrow}\:\;}({\forall\,y\;\;} {\mathit{Child}}(y,{\mathit{Owner}}(x)) {\:\;{\Rightarrow}\:\;}\lnot {\mathit{Bites}}(x,y))$.<br>

    4.  $\lnot {\exists\,x\;\;} {\mathit{Dog}}(x) {\:\;{\Rightarrow}\:\;}({\exists\,y\;\;} {\mathit{Child}}(y,{\mathit{Owner}}(x)) \land {\mathit{Bites}}(x,y))$.<br>

4.  Everyone’s zip code within a state has the same first digit.<br>

    1.  ${\forall\,x,s,z_1\;\;} [{\mathit{State}}(s) \land {\mathit{LivesIn}}(x,s) \land {\mathit{Zip}}(x){ {\,=\,}}z_1] {\:\;{\Rightarrow}\:\;}{}$\
        $[{\forall\,y,z_2\;\;} {\mathit{LivesIn}}(y,s) \land {\mathit{Zip}}(y){ {\,=\,}}z_2 {\:\;{\Rightarrow}\:\;}{\mathit{Digit}}(1,z_1) { {\,=\,}}{\mathit{Digit}}(1,z_2) ]$.<br>

    2.  ${\forall\,x,s\;\;} [{\mathit{State}}(s) \land {\mathit{LivesIn}}(x,s) \land {\exists\,z_1\;\;} {\mathit{Zip}}(x){ {\,=\,}}z_1] {\:\;{\Rightarrow}\:\;}{}$\
        $ [{\forall\,y,z_2\;\;} {\mathit{LivesIn}}(y,s) \land {\mathit{Zip}}(y){ {\,=\,}}z_2 \land {\mathit{Digit}}(1,z_1) { {\,=\,}}{\mathit{Digit}}(1,z_2) ]$.<br>

    3.  ${\forall\,x,y,s\;\;} {\mathit{State}}(s) \land {\mathit{LivesIn}}(x,s) \land {\mathit{LivesIn}}(y,s) {\:\;{\Rightarrow}\:\;}{\mathit{Digit}}(1,{\mathit{Zip}}(x){ {\,=\,}}{\mathit{Zip}}(y))$.<br>

    4.  ${\forall\,x,y,s\;\;} {\mathit{State}}(s) \land {\mathit{LivesIn}}(x,s) \land {\mathit{LivesIn}}(y,s) {\:\;{\Rightarrow}\:\;}{}$\
        ${\mathit{Digit}}(1,{\mathit{Zip}}(x)) { {\,=\,}}{\mathit{Digit}}(1,{\mathit{Zip}}(y))$.
<br>
