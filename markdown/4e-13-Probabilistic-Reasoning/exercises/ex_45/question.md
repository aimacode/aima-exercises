

Alice, Bob, Carol, and Dave are being given some money, but they have to share it in a very particular way:<br>

<ul>
  <li>
    First, Alice will be given an integer number of dollars $A$, chosen uniformly at random between 1 and 100 (inclusive).
  </li>
  <li>
    Then Bob receives from Alice an integer number of dollars $B$, chosen uniformly at random between 1 and $A$ (inclusive).
  </li>
  <li>
    Then Carol receives from Bob an integer number of dollars $C$, chosen uniformly at random between 1 and $B$ (inclusive).
  </li>
  <li>
    Then Dave receives from Carol an integer number of dollars $D$, chosen uniformly at random between 1 and $C$ (inclusive).
  </li>
</ul>

1.  Draw the Bayes net with variables $A$, $B$, $C$, $D$ that corresponds to this process.<br>

2.  Write down an exact formula for $P(B= b)$, the probability that Bob receives $b$ dollars. (Your answer may contain a summation.)<br>

3.  Show that $P(A= a\,|\, B= b)$ is proportional to $1/a$.<br>

4.  Suppose Dave receives \$5 from Carol. You would like to estimate the probability $P(A\gt 50 \,|\, D= 5)$. Your first attempt uses rejection prior sampling, generating the following samples from the prior:<br>

    <div style="text-align:center">
    $(A = 52, B = 21, C = 10, D = 5)$<br>

    $(A = 34, B = 21, C = 6, D = 3)$<br>

    $(A = 96, B = 48, C = 12, D = 2)$<br>

    $(A = 13, B = 12, C = 10, D = 1)$<br>

    $(A = 54, B = 12, C = 11, D = 6)$<br>

    $(A = 91, B = 32, C = 31, D = 29)$
    </div>

    What is the estimated probability for the query based on these samples?<br>

5.  Your next attempt uses likelihood weighting, generating the following samples:<br>

    <div style="text-align:center">
    $(S = 52, J = 21, B = 10, X = 5)$<br>

    $(S = 34, J = 21, B = 4, X = 5)$<br>

    $(S = 87, J = 12, B = 10, X = 5)$<br>

    $(S = 41, J = 12, B = 5, X = 5)$<br>

    $(S = 91, J = 32, B = 4, X = 5)$<br>
    </div>

    Calculate the weights for each sample and find the estimated value for the query.
