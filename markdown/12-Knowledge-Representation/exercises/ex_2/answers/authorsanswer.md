Most schools distinguish between required courses and elected courses, and between courses inside the department and outside the department. For each of these, there may be requirements for the number of courses, the number of units (since different courses may carry different numbers of units), and on grade point averages. We show our chosen vocabulary by example:

Student Jones' complete course of study for the whole college career consists of Math1, CS1, CS2, CS3, CS21, CS33 and CS34, and some other courses outside the major.

$$\begin{array}{lll} Take(Jones,\\ \;\{Math1,EE1,Bio24,CS1,CS2,CS3,CS21,CS33,CS34|others\}) \end{array}$$

Jones meets the requirements for a major in Computer Science

$$\begin{array}{lll} Major(Jones,CS) \end{array}$$

Courses Math1, CS1, CS2, and CS3 are required for a Computer Science major.

$$\begin{array}{lll} Required(\{Math1, CS1, CS2, CS3\},CS) \\ \forall\,s,d\; Required(s,d) \Leftrightarrow \\ \qquad (\forall\,p\;\exists\,others\; Major(p,d) \Rightarrow Take(p,Union(s,others))) \end{array}$$

A student must take at least 18 units in the CS department to get a degree in CS.

$$\begin{array}{lll} Department(CS1) = CS \land Department(Math1) = Math \land \ldots\\ Units(CS1) = 3 \land Units(CS2) = 4 \land \ldots\\ RequiredUnitsIn(18,CS) \\ \forall\,u,d\; RequiredUnitsIn(u,d) \Leftrightarrow \\ \qquad (\forall\,p\;\exists\,s,others\; Major(p,d) \Rightarrow Take(p,Union(s,others))\\ \qquad \ \ {}\land AllInDepartment(s,d) \land TotalUnits(s) \ge u) \\ \forall\,s,d\; AllInDepartment(s,d) \Leftrightarrow (\forall\,c\; c \in s \Rightarrow Department(c)= d)\\ TotalUnits(\{\}) = 0 \\ \forall\,c,s\; TotalUnits(\{c|s\}) = Units(c) + TotalUnits(s) \end{array}$$

One can easily imagine other kinds of requirements; these just give you a flavor.

In this solution we took "over an extended period" to mean that we should recommend a set of courses to take, without scheduling them on a semester-by-semester basis. If you wanted to do that, you would need additional information such as when courses are taught, what is a reasonable course load in a semester, and what courses are prerequisites for what others. For example:

$$\begin{array}{lll} Taught(CS1,Fall) \\ Prerequisites(\{CS1,CS2\},CS3) \\ TakeInSemester(Jones,Fall95,\{Math1,CS1,English1,History1\}) \\ MaxCoursesPerSemester(5) \end{array}$$

The problem with finding the *best* program of study is in defining what *best* means to the student. It is easy enough to say that all other things being equal, one prefers a good teacher to a bad one, or an interesting course to a boring one. But how do you decide which is best when one course has a better teacher and is expected to be easier, while an alternative is more interesting and provides one more credit? Chapter 16 uses utility theory to address this. If you can provide a way of weighing these elements against each other, then you can choose a best program of study; otherwise you can only eliminate some programs as being worse than others, but can't pick an absolute best one. Complexity is a further problem: with a general-purpose theorem-prover it's hard to do much more than enumerate legal programs and pick the best.
