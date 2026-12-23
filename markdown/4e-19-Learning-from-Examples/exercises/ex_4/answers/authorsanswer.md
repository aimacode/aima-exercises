**a.** Bagging: Select $N$ examples, with replacement, from the training set of $N$ examples, $K$ times, and run a machine learning algorithm on each set, to get $K$ individual hypotheses. The resulting ensemble hypothesis is a function that polls each of the $K$ individuals and averages their result (for classification, takes the plurality vote).

**b.** Boosting: An ensemble method where models vote, as in bagging, but hypotheses that do better get more votes, and the training sets are chosen to concentrate on fixing the errors that the ensemble is making.

**c.** Stacking: An ensemble method that combines individual hypotheses from different machine learning model classes (as contrasted with bagging, which combines $K$ hypotheses from the same model class).

**d.** Random forest: a way of bagging decision trees but introducing randomness so that the individual trees are less similar to each other.
