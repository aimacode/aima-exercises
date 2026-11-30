The numbers depend on the day the queries are run, so what follows is the procedure and the kind of differences one should expect; the exercise is meant to be done, not copied.

**Test set.** The queries should cover different information needs, because engines differ by type of query. For example:

1. navigational: *university of pisa*, *python documentation*;
2. factual: *boiling point of ethanol*, *who wrote the federalist papers*;
3. informational, broad: *causes of the french revolution*, *how does a heat pump work*;
4. informational, narrow or technical: *viterbi algorithm complexity*, *aima exercise passive adp agent improper policy*;
5. ambiguous: *jaguar speed*, *python*.

For each query and engine, record the first 10 organic results (excluding ads), and judge each one relevant or not *before* comparing engines, with a written criterion per query (e.g., for *jaguar speed*, a page giving the running speed of the animal is relevant, a car review is not), ideally with the engine's name hidden. Then

$$P@k = \frac{\#\text{relevant documents among the first } k}{k}\ , \qquad k = 1, 3, 10\ ,$$

averaged over the 10 queries for each engine. With only 10 queries and binary judgments, differences of 0.1 in $P@10$ are within noise, so one should report the per-query table too.

**What one typically finds, and why.** $P@1$ is close to 1 for all major engines on navigational and simple factual queries, since these are the queries on which they are tuned and for which link analysis (PageRank-like authority) and click data point clearly to one page; many factual queries are now answered by a box above the results, which has to be counted or excluded consistently. Differences show up at $P@10$ and on rare, technical or ambiguous queries. The reasons are: (i) different index coverage and freshness (a page that is not indexed cannot be retrieved); (ii) different ranking functions, i.e., the weights given to text match (BM25-style scores), link authority, freshness, and learned signals from user clicks, which favor the majority meaning of an ambiguous query; (iii) diversification policies (one engine shows several meanings of *jaguar*, another only the most popular); (iv) personalization and location, which also make the results differ between users of the same engine; and (v) the amount of space taken by ads, shopping and "answer" boxes. Small differences on this scale say little: engines are compared reliably only on thousands of queries with graded judgments.
