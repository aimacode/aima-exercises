**a.** Supposing that $q_1$ and $q_2$ are in detailed balance we have:

$$\begin{aligned} \pi(\mathbf{x}) (\alpha q_1(\mathbf{x}\rightarrow \mathbf{x}') + (1-\alpha)q_2(\mathbf{x}\rightarrow \mathbf{x}') ) &= \alpha \pi(\mathbf{x}) q_1(\mathbf{x}\rightarrow \mathbf{x}') + (1-\alpha) \pi(\mathbf{x}) q_2(\mathbf{x}\rightarrow \mathbf{x}') \\ &= \alpha \pi(\mathbf{x}') q_1(\mathbf{x}'\rightarrow \mathbf{x}) + (1-\alpha) \pi(\mathbf{x}') q_2(\mathbf{x}'\rightarrow \mathbf{x}) \\ &= \pi(\mathbf{x}') (\alpha q_1(\mathbf{x}'\rightarrow \mathbf{x}) + (1-\alpha)q_2(\mathbf{x}'\rightarrow \mathbf{x}) ) \end{aligned}$$

**b.** The sequential composition is defined by

$$(q_1\circ q_2)(\mathbf{x}\rightarrow \mathbf{x}') = \sum_{\mathbf{x}''} q_1(\mathbf{x}\rightarrow \mathbf{x}'') q_2(\mathbf{x}''\rightarrow \mathbf{x}').$$

If $q_1$ and $q_2$ both have $\pi$ as their stationary distribution, then:

$$\begin{aligned}  \sum_{\mathbf{x}} \pi(\mathbf{x}) (q_1\circ q_2)(\mathbf{x}\rightarrow \mathbf{x}')  &= \sum_{\mathbf{x}} \pi(\mathbf{x}) \sum_{\mathbf{x}''} q_1(\mathbf{x}\rightarrow \mathbf{x}'') q_2(\mathbf{x}''\rightarrow \mathbf{x}') \\  &= \sum_{\mathbf{x}''} q_2(\mathbf{x}''\rightarrow \mathbf{x}') \sum_{\mathbf{x}} \pi(\mathbf{x}) q_1(\mathbf{x}\rightarrow \mathbf{x}'') \\  &= \sum_{\mathbf{x}''} q_2(\mathbf{x}''\rightarrow \mathbf{x}') \pi(\mathbf{x}'') \\   &= \pi(\mathbf{x}') \end{aligned}$$
