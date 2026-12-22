Deep learning is covered in Section 1.3.8, where it is defined as "machine learning using multiple layers of simple, adjustable computing elements." Thus, it is a particular branch of machine learning, which is itself a subfield of AI. Since many AI systems do not use learning at all, and there are many effective machine learning techniques that are unrelated to deep learning, the view (often expressed in popular articles on AI) that deep learning has "replaced" AI is wrong for multiple reasons.

Some of the key technical ideas are the following (see also Chapter 21):

- *Networks of simple, adjustable computing elements*: McCulloch and Pitts (1943), drawing on Rashevsky (1936, 1938).

- *Backpropagation*, i.e., a localized way of computing gradients of functions expressed by networks of computing elements, based on the chain rule of calculus: Kelley (1960) and Bryson (1962). For neural network learning specifically, Werbos (1974) preceded by more than a decade the much better-known work of Rumelhart et al. (1986).

- *Convolutional networks* with many copies of small subnetworks, all sharing the same patterns of weights: this is usually attributed to work in the 1990s on handwritten digit recognition by LeCun et al. (1995) at AT&amp;T Bell Labs. LeCun et al. (2015) acknowledge the influence of the **neocognitron** model (Fukushima, 1980), which in turn was inspired by the neuroscience work of Hubel and Wiesel (1959, 1962).

- *Stochastic gradient descent* to facilitate learning in deep networks: as described in the historical notes section of Chapter 19, Robbins and Monro (1951) explored stochastic approximations to gradient methods, including convergence properties; the first application to neural networks was by Rosenblatt (1960) and independently by Widrow and Hoff (1960) in their Adaline networks.
