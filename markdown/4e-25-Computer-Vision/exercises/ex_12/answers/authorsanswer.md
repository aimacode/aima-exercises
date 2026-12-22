A good survey is [arxiv.org/abs/1704.04861](https://arxiv.org/abs/1704.04861), which describes MobileNets, which were designed for this purpose. Some things to try:

1.  Use a smaller network with fewer convolutional blocks and fewer parameters.

2.  Experiment with hyperparameters for the size of the model, such as a width multiplier, and understand the tradeoffs of accuracy versus model size, so that you can pick an appropriate size based on the available device.

3.  Quantize your network: instead of using 32-bit or 64-bit floating point numbers, scale that down to 8-bit integers and reduce memory and CPU demand, at the cost of some loss in accuracy. Quantization is directly supported by platforms such as TensorFlow Mobile and Caffe2Go.

4.  You can reduce the resolution of images you process (and thus the size of the network). You may only need 100 pixels on a side, not thousands of pixels.
