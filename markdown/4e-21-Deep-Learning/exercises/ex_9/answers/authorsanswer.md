**a.**

(i) Overfitting.

(ii) Either answer is fine, with a justification. Add extra features: adding some really good features could better capture the structure in the data. Remove some features: the model may be using the noise in the abundant feature set to overfit to the training data rather than learning any meaningful underlying structure.

(iii) Collect more data. More data should yield a more representative sample of the true distribution of the data. Less data is more susceptible to overfitting.

**b.**

(i) Underfitting.

(ii) Add extra features. Under the current feature representation, we are unable to accurately model the training data for the purpose of the classification task we're interested in. The classifier may be able to deduce more information about the connections between data points and their classes from additional features, allowing it to better model the data for the classification task. For example, a linear perceptron could not accurately model two classes separated by a circle in a 2-dimensional feature space, but by using quadratic features in a kernel perceptron, we can find a perfect separating hyperplane.

(iii) Collect more training data, or neither. More training data can only be a good thing. Neither is also a good answer: given that training and hold-out validation already achieve the same performance, likely the underlying problem is not a lack of training data.

**c.** Yes, this is a problem. The classifier is overfitting the training set. The fact that it had perfect accuracy with random labels suggests that it does not learn any real underlying structure in the data; it most likely essentially memorized each of the training cases.
