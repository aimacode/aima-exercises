

So far we've concentrated on word embeddings to represent the fundamental units of text. But it is also possible to have a <b>character-level model</b>. Read Andrej Karpathy's 2015 article <i>The Unreasonable Effectiveness of Recurrent Neural Networks</i> and download his <code>char-rnn</code> code (the PyTorch version at <a href="https://github.com/jcjohnson/torch-rnn">github.com/jcjohnson/torch-rnn</a> is easier to use than the original version at <a href="https://github.com/karpathy/char-rnn">github.com/karpathy/char-rnn</a>). Train the model on text of your choice.<br>

1.  Show how the randomly generated text improves with more iterations of training.<br>

2.  Find any other interesting properties of the model on your text.<br>

3.  Replicate some of Karpathy's findings, such as the fact that some cells learn to count nesting level of parentheses.<br>

4.  Compare the character-level RNN model to a character-level $n$-gram model as described in Yoav Goldberg's <i>The unreasonable effectiveness of Character-level Language Models (and why RNNs are still cool)</i> at <a href="https://nbviewer.jupyter.org/gist/yoavg/d76121dfde2618422139">nbviewer.jupyter.org/gist/yoavg/d76121dfde2618422139</a>.<br>

5.  What do you see as the differences between RNN and $n$-gram models?
