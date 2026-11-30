

The following Prolog code defines a predicate <code>P</code>. (Remember
that uppercase terms are variables, not constants, in Prolog.)<br>

        P(X,[X|Y]).
        P(X,[Y|Z]) :- P(X,Z).

1.  Show proof trees and solutions for the queries
    <code>P(A,[2,1,3])</code> and <code>P(2,[1,A,3])</code>.<br>

2.  What standard list operation does <code>P</code> represent?<br>
