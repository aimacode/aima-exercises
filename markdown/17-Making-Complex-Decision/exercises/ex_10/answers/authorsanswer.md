In the policies below the top row of the grid is printed first, and u, d, l, r stand for Up, Down, Left, Right.

1.  $r = -100$.

    ```
    r r .
    d r u
    r r u
    ```

    Here, the agent tries to reach the goal quickly, subject to attempting to avoid the square $(1, 3)$ as much as possible. Note that the agent will choose to move Down in square $(1, 2)$ in order to actively avoid the possibility of "accidentally" moving into the square $(1, 3)$ if it tried to move Right instead, since the penalty for moving into square $(1, 3)$ is so great.

    (With $r = 100$, as printed in the 4th edition, the policy is the same as for $r = +3$ in part 4.)

2.  $r = -3$.

    ```
    r r .
    r r u
    r r u
    ```

    Here, the agent again tries to reach the goal as fast as possible while attempting to avoid the square $(1, 3)$, but the penalty for square $(1, 3)$ is not so great that the agent will try to actively avoid it at all costs. Thus, the agent will choose to move Right in square $(1, 2)$ in order to try to get closer to the goal even if it occasionally will result in a transition to square $(1, 3)$.

3.  $r = 0$.

    ```
    r r .
    u u u
    u u u
    ```

    Here, the agent again tries to reach the goal as fast as possible, but will try to do so via a path that includes square $(1, 3)$ if possible. This results from the fact that square $(1, 3)$ does not incur the reward of $-1$ in all other non-goal states, so reaching the goal via a path through that square can potentially have slightly greater reward than another path of equal length that does not pass through $(1, 3)$.

4.  $r = +3$.

    ```
    u l .
    u l d
    u l l
    ```

    Here, staying in square $(1, 3)$ forever is worth about $3/(1-0.99) = 300$, far more than the reward of 10 for reaching the goal, so the agent heads for $(1, 3)$ and stays there by moving into the wall (Up or Left are equally good), and in square $(3, 2)$ it moves Down, away from the goal, so as never to enter the terminal state by accident.
