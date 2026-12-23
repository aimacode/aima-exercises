The examples map from $[x_1,x_2]$ to $[x_1,x_1\,x_2]$ coordinates as follows:

$[-1,-1]$ (negative) maps to $[-1,+1]$

$[-1,+1]$ (positive) maps to $[-1,-1]$

$[+1,-1]$ (positive) maps to $[+1,-1]$

$[+1,+1]$ (negative) maps to $[+1,+1]$

Thus, the positive examples have $x_1x_2= -1$ and the negative examples have $x_1x_2= +1$. The maximum margin separator is the line $x_1x_2= 0$, with a margin of 2 (the width of the band between the lines $x_1x_2= -1$ and $x_1x_2= +1$, twice the distance 1 from the separator to the nearest points). The separator corresponds to the $x_1= 0$ *and* $x_2= 0$ axes in the original space&mdash;this can be thought of as the limit of a hyperbolic separator with two branches.
