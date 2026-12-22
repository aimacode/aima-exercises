**a.** Either True or False is an acceptable answer. A Perceiver can be interpreted as an RNN, with each layer in the network serving as a step. But it can also be seen as a version of a Transformer, which processes the input all at once, with positional encodings.

**b.** False. Perceiver does not use convolutional units; instead it directly attends to pixels.

**c.** False (arguably). Perceiver maps a large input array to a small latent array and then to an output such as class scores; producing output sequences requires the later Perceiver IO.

**d.** True. Perceiver is a variant of the Transformer model.

**e.** True. Perceiver has minimal inductive biases and wants the data to speak for itself; it is designed to be efficient with billions of examples, each with 100,000 input features.

**f.** False. Perceiver handles those modalities, but the architecture does not bias towards any particular type of input.

**g.** False. Perceiver's performance on image tasks is comparable to a CNN model, not worse.

**h.** False. Perceiver does indeed perform well on a variety of tasks, but its lack of inductive bias means it is susceptible to overfitting.
