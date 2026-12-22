

Run a word embedding visualization tool such as <a href="https://projector.tensorflow.org/">projector.tensorflow.org/</a> and try to get a feel for how the embeddings work: what words are near each other? Are there surprises for unrelated words that are near or related words that are far apart? Report on your findings. Consider:<br>

1.  Common concrete nouns like "people" or "year" or "dog."<br>

2.  The most common words, which carry little meaning: "the," "be," "of," "to," etc.<br>

3.  Abstract concepts like "configuration" or "topological."<br>

4.  Words that are part of sequential series such as numbers, months, presidents, days of the week (is "Monday" closer to "Sunday" or "Tuesday" or "Friday"?).<br>

5.  Words that are part of unordered groups such as "France" or "Maine" or "lion."<br>

6.  Ambiguous words (is "Turkey" grouped with countries or birds?).<br>

7.  UMAP versus T-SNE versus PCA visualizations.<br>

8.  What words are at the periphery of the embedding? Near the center? Is that significant? Try changing the principal components that are mapped to each of the XYZ axes in PCA and see what difference that makes.<br>

9.  What else can you explore?
