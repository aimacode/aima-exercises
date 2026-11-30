Take tennis. The learner is the player; the performance element is the policy that maps what the player perceives to the next stroke or movement.

**Percepts**: the position, speed and spin of the ball (seen and heard), the position and posture of the opponent, one's own body position and balance (proprioception), the score, the feel of the racket on impact, and the comments of a coach.

**Actions**: moving around the court (split step, sprints, recovery), choosing and executing strokes (grip, swing path, racket angle, timing, force), serving, and tactical choices such as where to aim and when to come to the net.

**Subfunctions to learn**, with their inputs and outputs:

- *ball trajectory prediction*: from the early part of the ball's flight and the opponent's swing, predict where and when the ball will bounce and arrive. The examples come for free, since one later sees where the ball actually went (self-supervised, i.e., supervised with labels supplied by the environment);
- *motor control*: from the desired outcome (target point, speed, spin) and the incoming ball, produce the muscle commands of the stroke. The feedback is where the ball lands, which tells how to correct the stroke, plus explicit corrections from a coach (supervised);
- *opponent model*: from the opponent's position and history, predict the likely next shot, learned from observed rallies;
- *tactics*: from the game situation, choose the shot that maximizes the chance of winning the point. Here the only feedback is winning or losing points, games and matches, often long after the decisive choice.

**Supervised or reinforcement?** Both. Low-level skills such as predicting the ball and correcting a stroke get immediate, specific feedback, and drills with a coach saying "racket face more closed" are close to supervised learning. The overall task, however, gets its main feedback as a delayed reward (points and matches won), with no one telling the player what the correct action was in each situation; learning which strategy wins is reinforcement learning, with the usual credit-assignment problem.
