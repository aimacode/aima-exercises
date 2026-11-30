Recall that $\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:t}) = \alpha\, \mathbf{f}_{1:k} \times \mathbf{b}_{k+1:t}$, with $\mathbf{f}_{1:k} = \textsc{Forward}(\mathbf{f}_{1:k-1}, \mathbf{e}_k)$ and $\mathbf{b}_{k+1:t} = \textsc{Backward}(\mathbf{b}_{k+2:t}, \mathbf{e}_{k+1})$, $\mathbf{b}_{t+1:t}=\mathbf{1}$.

**a.** For $k \le h$: starting from $\mathbf{f}_{1:0}$ and applying $\textsc{Forward}$ with $\mathbf{e}_1,\ldots,\mathbf{e}_k$ gives $\mathbf{f}_{1:k}$, using only evidence in $\mathbf{e}_{1:h}$. Starting from $\mathbf{b}_{h+1:t}$ and applying $\textsc{Backward}$ with $\mathbf{e}_h, \mathbf{e}_{h-1}, \ldots, \mathbf{e}_{k+1}$ gives $\mathbf{b}_{k+1:t}$, again using only evidence in $\mathbf{e}_{1:h}$ (for $k=h$ no step is needed). The two messages give $\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:t})$. So the first half needs only $\mathbf{f}_{1:0}$, $\mathbf{b}_{h+1:t}$ and $\mathbf{e}_{1:h}$: the evidence of the second half enters only through $\mathbf{b}_{h+1:t}$.

**b.** Symmetrically, for $k = h+1, \ldots, t$ the smoothed estimate can be computed from the forward message $\mathbf{f}_{1:h}$, the backward message $\mathbf{b}_{t+1:t}=\mathbf{1}$, and the evidence $\mathbf{e}_{h+1:t}$: forward from $\mathbf{f}_{1:h}$ with $\mathbf{e}_{h+1},\ldots,\mathbf{e}_k$, backward from $\mathbf{1}$ with $\mathbf{e}_t,\ldots,\mathbf{e}_{k+1}$.

**c.** The recursive procedure works on a segment $[lo, hi]$ given $\mathbf{f}_{1:lo-1}$ and $\mathbf{b}_{hi+1:t}$. It runs forward from $lo$ to the middle $mid$ to get $\mathbf{f}_{1:mid}$, backward from $hi$ to $mid+1$ to get $\mathbf{b}_{mid+1:t}$, and then recurses on $[lo, mid]$ with $(\mathbf{f}_{1:lo-1}, \mathbf{b}_{mid+1:t})$ and on $[mid+1, hi]$ with $(\mathbf{f}_{1:mid}, \mathbf{b}_{hi+1:t})$; a segment of length 1 outputs $\alpha\,\textsc{Forward}(\mathbf{f}_{1:lo-1},\mathbf{e}_{lo}) \times \mathbf{b}_{lo+1:t}$. For a general HMM in matrix form (transition matrix $\mathbf{T}$, $\mathbf{O}_e$ the diagonal of $P(e \mid X)$, stored as a vector):

```python
import numpy as np

def forward(T, O, f, e):
    """f_{1:k+1} from f_{1:k}."""
    f = O[e] * (T.T @ f)
    return f / f.sum()

def backward(T, O, b, e):
    """b_{k:t} from b_{k+1:t}."""
    return T @ (O[e] * b)

def smooth(T, O, f, b, ev, lo, hi, out):
    """f = f_{1:lo-1}, b = b_{hi+1:t}; sets out[k] = P(X_k | e_{1:t}) for lo <= k <= hi."""
    if lo == hi:
        s = forward(T, O, f, ev[lo]) * b
        out[lo] = s / s.sum()
        return
    mid = (lo + hi) // 2
    fm = f
    for k in range(lo, mid + 1):
        fm = forward(T, O, fm, ev[k])      # f_{1:mid}
    bm = b
    for k in range(hi, mid, -1):
        bm = backward(T, O, bm, ev[k])     # b_{mid+1:t}
    smooth(T, O, f, bm, ev, lo, mid, out)
    smooth(T, O, fm, b, ev, mid + 1, hi, out)

def island_smoothing(T, O, prior, ev):
    """ev[1..t] is the evidence (ev[0] unused); returns {k: P(X_k | e_{1:t})}."""
    out = {}
    smooth(T, O, np.asarray(prior, float), np.ones(len(prior)), ev, 1, len(ev) - 1, out)
    return out

# umbrella world: gives the same values as forward_backward in aima-python
T = np.array([[0.7, 0.3], [0.3, 0.7]])
O = {True: np.array([0.9, 0.2]), False: np.array([0.1, 0.8])}
print(island_smoothing(T, O, [0.5, 0.5], [None, True, True, False, True, True]))
```

Only the messages along the current recursion path are kept; the evidence is read again in each pass (from a file or a sensor log), which is the whole point of the algorithm.

**d.** Let $S$ be the size of a message (the number of states) and treat each $\textsc{Forward}$ or $\textsc{Backward}$ step as costing $C$. A call on a segment of length $n$ does about $n$ steps and makes two calls on segments of length $n/2$, so $T(n) = 2T(n/2)+O(n)$, i.e., the time is $O(C\,t\log_2 t)$, against $O(C\,t)$ for the ordinary forward–backward algorithm. Each level of the recursion keeps two messages, and the depth is $\log_2 t$, so the space is $O(S\log_2 t)$, against $O(S\,t)$.

Dividing each segment into $k$ pieces, a call stores the $k-1$ forward messages at the internal boundaries during the forward pass and the $k-1$ backward messages during the backward pass, then recurses on each piece: the time is $T(n) = kT(n/k)+O(n) = O(C\,t\log_k t)$ and the space $O(k\,S\log_k t)$. Larger $k$ trades space for time; at $k=t$ the algorithm is the standard forward–backward algorithm, with linear time and linear space, and the space is smallest for $k=2$ or 3 (the function $k/\ln k$ is minimized at $k=e$).
