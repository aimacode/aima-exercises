The dates are: Kennedy was born on May 29, 1917, was president from January 20, 1961, and died in office on November 22, 1963. Johnson was born on August 27, 1908, was president from November 22, 1963 (he took the oath on the day of Kennedy's death) to January 20, 1969, and died on January 22, 1973; Obama was born on August 4, 1961. We take the infancy of Kennedy as his first two years, and we use the relations of Allen with the names of the chapter, in their strict form ($\mathit{Starts}(i,j)$: same beginning and $i$ ends first; $\mathit{Finishes}(i,j)$: same end and $i$ begins later).

| Pair | Relation |
|---|---|
| $LK$, $IK$ | $\mathit{Starts}(IK, LK)$ |
| $LK$, $PK$ | $\mathit{Finishes}(PK, LK)$ |
| $LK$, $LJ$ | $\mathit{During}(LK, LJ)$ |
| $LK$, $PJ$ | $\mathit{Meet}(LK, PJ)$ |
| $LK$, $LO$ | $\mathit{Overlap}(LK, LO)$ |
| $IK$, $PK$ | $\mathit{Before}(IK, PK)$ |
| $IK$, $LJ$ | $\mathit{During}(IK, LJ)$ |
| $IK$, $PJ$ | $\mathit{Before}(IK, PJ)$ |
| $IK$, $LO$ | $\mathit{Before}(IK, LO)$ |
| $PK$, $LJ$ | $\mathit{During}(PK, LJ)$ |
| $PK$, $PJ$ | $\mathit{Meet}(PK, PJ)$ |
| $PK$, $LO$ | $\mathit{Overlap}(PK, LO)$ |
| $LJ$, $PJ$ | $\mathit{During}(PJ, LJ)$ |
| $LJ$, $LO$ | $\mathit{Overlap}(LJ, LO)$ |
| $PJ$, $LO$ | $\mathit{During}(PJ, LO)$ |

The two $\mathit{Meet}$ relations hold at the granularity of days (Johnson was sworn in about an hour and a half after Kennedy's death, so at the granularity of minutes they are $\mathit{Before}$); the relations with $LO$ assume only that Obama's life extends beyond 1973, which is the case.
