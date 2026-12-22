There are 18 solutions for coloring Australia with three colors. Start with *SA*, which can have any of three colors. Then moving clockwise, *WA* can have either of the other two colors, and everything else is strictly determined; that makes 6 possibilities for the mainland, times 3 for Tasmania yields 18. There are no solutions with 2 colors, because there are several places where three territories all neighbor each other. There are 768 solutions with four colors, as demonstrated by the following program (which also verifies the other counts with the result: 3: 18, 4: 768, 2: 0).

```python
from itertools import product

def valid(WA, NT, SA, Q, NSW, V, T) -> bool:
    """Is this assignment of colors to territories valid?"""
    return (SA not in {WA, NT, Q, NSW, V}
            and WA != NT != Q != NSW != V)

{N: sum(valid(*colors) for colors in product(range(N), repeat=7))
 for N in (3, 4, 2)}
```
