**Program.** States are URLs, the successors of a page are the URLs it links to, and the goal test compares with the target URL (after removing the `#fragment`). Breadth-first graph search finds a path with the fewest links.

```python
from collections import deque
from html.parser import HTMLParser
from urllib.parse import urljoin, urldefrag
from urllib.request import Request, urlopen


class LinkParser(HTMLParser):
    def __init__(self, base):
        super().__init__()
        self.base, self.links = base, []

    def handle_starttag(self, tag, attrs):
        href = dict(attrs).get('href') if tag == 'a' else None
        if href:
            url = urldefrag(urljoin(self.base, href))[0]
            if url.startswith(('http://', 'https://')):
                self.links.append(url)


def links(url):
    """Successor function: the URLs linked from the page at url."""
    try:
        with urlopen(Request(url, headers={'User-Agent': 'link-path-search'}), timeout=10) as r:
            if 'html' not in r.headers.get('Content-Type', ''):
                return []
            parser = LinkParser(r.geturl())
            parser.feed(r.read(2_000_000).decode('utf-8', errors='replace'))
            return parser.links
    except Exception:            # unreachable page, bad URL, timeout: no successors
        return []


def link_path(start, goal, max_pages=10_000):
    """Breadth-first graph search for a shortest chain of links from start to goal."""
    if start == goal:
        return [start]
    parent, frontier = {start: None}, deque([start])
    while frontier and len(parent) < max_pages:
        page = frontier.popleft()
        for url in links(page):
            if url not in parent:
                parent[url] = page
                if url == goal:                     # goal test on generation
                    path = [url]
                    while parent[path[-1]]:
                        path.append(parent[path[-1]])
                    return path[::-1]
                frontier.append(url)
    return None
```

**Search strategy.** The cost that matters is the number of pages fetched, since each fetch takes from tens of milliseconds to seconds, while the branching factor is large (tens to hundreds of links per page) and the graph is effectively infinite. Breadth-first search finds the shortest chain and does not get lost down an infinite branch, as depth-first search would, but its cost is about $b^d$ fetches, which limits it to paths of 2 or 3 links between unrelated pages. Two improvements are worth making: (i) a greedy best-first or A*-like search with a heuristic estimating how close a page is to the target, e.g., the similarity between the page's text (or its URL and domain) and the target page's text, which follows topical links and usually finds long paths after few fetches, though without guarantee of the shortest; (ii) fetching pages in parallel, which does not change the strategy but divides the waiting time.

**Bidirectional search.** It would be very effective, since it reduces the cost from $O(b^d)$ to $O(b^{d/2})$; the difficulty is that it needs predecessors, i.e., the pages linking *to* a given page, and the Web provides only forward links. Predecessors can only be obtained from a precomputed index of the Web's link graph.

**A search engine as predecessor function.** Partially. Some search engines used to support queries for the pages linking to a given URL (Google's `link:` operator, discontinued in 2017), and today backlink data are offered by SEO services and, at the level of hosts and domains, by the web graphs published by Common Crawl. Such sources can implement an approximate predecessor function, but they are incomplete (they only know the pages they crawled), out of date, and often limited to a sample of the backlinks, and each query has a cost and rate limits. So bidirectional search with a search engine can find paths quickly when it works, but it is not complete: it may miss paths that the forward search would find.
