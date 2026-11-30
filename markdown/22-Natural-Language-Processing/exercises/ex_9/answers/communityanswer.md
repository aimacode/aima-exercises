The index meant here is an inverted index: for each term, the list (postings list) of the pages that contain it. Its size is dominated by the postings.

**Assumptions.**

- $10^{11}$ pages; an average page has about 1,000 words of text (after removing markup), of which about 400 distinct terms;
- hence $10^{11} \times 400 = 4\times 10^{13}$ postings (one per page–term pair) and $10^{14}$ word occurrences;
- each posting stores a page identifier and the term frequency; a page identifier needs $\lceil\log_2 10^{11}\rceil = 37$ bits, about 5 bytes uncompressed, and the frequency 1 byte;
- to support phrase queries and proximity ranking, the index also stores the position of each occurrence, 4 bytes uncompressed;
- compression: in a postings list sorted by page identifier, one stores the gaps between successive identifiers with a variable-length code, which takes on average 1 to 2 bytes; positions, stored as gaps too, take about 1.5 bytes.

**Estimate.**

| component | uncompressed | compressed |
|---|---|---|
| postings (page id + frequency), $4\times 10^{13}$ | $\times 6$ B $= 240$ TB | $\times 2$ B $= 80$ TB |
| positions, $10^{14}$ | $\times 4$ B $= 400$ TB | $\times 1.5$ B $= 150$ TB |
| vocabulary, $\approx 10^{10}$ terms (with misspellings, numbers, identifiers) $\times$ 30 B | 0.3 TB | 0.3 TB |
| per-page data (URL, title, PageRank, length), $10^{11} \times$ 200 B | 20 TB | 10 TB |
| **total** | $\approx 660$ TB | $\approx 240$ TB |

So the index takes of the order of a few hundred terabytes: about 100 TB if only page identifiers and frequencies are kept and compressed, about 650 TB uncompressed with positions. Two further factors are not part of the index proper but matter in practice: the index is replicated (say 3 times) for fault tolerance and query throughput, which brings it to around 1 PB; and if the engine also stores the pages themselves (for snippets and caching), at about 20 KB compressed per page that is a further $2\times 10^{15}$ bytes = 2 PB, more than the index.
