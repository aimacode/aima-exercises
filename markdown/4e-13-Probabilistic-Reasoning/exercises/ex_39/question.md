

1.  Consider answering $P( H \,|\, +f)$ by variable elimination in the Bayes nets $N$ and $N'$ shown in Figure 1, where the elimination order is alphabetical and all variables are binary. How large are the largest factors made during variable elimination for $N$ and $N'$?<br>

2.  Borrowing an idea from <b>cutset conditioning</b> in Chapter <a class="chapterRef" title="" href="#">csp-chapter</a>, we may be able to simplify variable elimination in $N$ by instantiating some variables. Let's pick an <b>instantiation set</b> to pretend to observe, and then do variable elimination with these additional instantiations.<br>

    Consider the original query $P(H \,|\, +f)$, but let $A$ be the instantiation set so $A= a$ is observed. Now the query is $H$ with observations $F = +f, A = a$.<br>

    &emsp;(i) What is the size of the largest factor made during variable elimination with the $A = a$ instantiation?<br>

    &emsp;(ii) Given a Bayes net over $n$ binary variables with $k$ variables chosen for the instantiation set, how many instantiations of the set are there?<br>

3.  Let's answer $P(H \,|\, +f)$ by variable elimination with the instantiations of $A$.<br>

    &emsp;(i) What quantity does variable elimination for $P(H \,|\, +f)$ with the $A = +a$ instantiation compute <i>without normalization</i>? That is, what is the last factor made by elimination?<br>

    &emsp;(ii) Let $I_+(H) = F(H,+a,+f)$ and $I_-(H) = F(H,-a,+f)$ be the last factors made by variable elimination with instantiations $A = +a$ and $A = -a$. How do we calculate the desired answer $P(+h \,|\, +f)$?<br>

4.  What is the time complexity of instantiated elimination, expressed in terms of $n$ (the number of variables), $k$ (the instantiation set size), $f$ (the dimension of the largest factor made by elimination without instantiation), and $i$ (the dimension of the largest factor made by elimination with instantiation)?<br>

<figure id="cuts-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/cuts-figure.svg" alt="cuts-figure" style="max-width:100%">
  <figcaption><center><b>Figure 1: Bayes nets for Exercise <a class="exerciseRef" title="" href="#">13.CUTS</a>.</b></center></figcaption>
</figure>
