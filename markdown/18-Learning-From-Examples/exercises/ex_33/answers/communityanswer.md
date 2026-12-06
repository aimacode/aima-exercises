Two facts do all the work. A labeling is realized by a linear separator iff there are $\mathbf{w}$ and $b$ with $\mathbf{w}\cdot\mathbf{x}_i + b > 0$ for the positive points and $< 0$ for the negative ones; and $N$ points are *affinely independent* when none of them is an affine combination of the others (3 non-collinear points in the plane, 4 non-coplanar points in space).

**Lemma 1 (independent points can always be separated).** If $\mathbf{x}_1,\ldots,\mathbf{x}_N \in \mathbb{R}^d$ are affinely independent, then $N \le d+1$, and for any labels $y_i \in \{+1,-1\}$ the linear system $\mathbf{w}\cdot\mathbf{x}_i + b = y_i$, $i = 1,\ldots,N$, has a solution: its matrix has rows $(\mathbf{x}_i, 1)$, which are linearly independent exactly because the points are affinely independent, so the $N$ equations in the $d+1$ unknowns $(\mathbf{w}, b)$ are consistent. The resulting $\mathbf{w}, b$ separate the points as required.

**Lemma 2 (Radon).** Any $d+2$ points in $\mathbb{R}^d$ can be split into two groups whose convex hulls intersect. Indeed, $d+2$ points in $\mathbb{R}^d$ are affinely dependent: there are $\lambda_i$, not all zero, with $\sum_i \lambda_i \mathbf{x}_i = \mathbf{0}$ and $\sum_i \lambda_i = 0$. Let $P = \{i : \lambda_i > 0\}$ and $Q = \{i : \lambda_i < 0\}$ (both nonempty) and $s = \sum_{i\in P}\lambda_i = \sum_{i\in Q}(-\lambda_i)$; then

$$\mathbf{p} = \sum_{i\in P}\frac{\lambda_i}{s}\,\mathbf{x}_i = \sum_{i\in Q}\frac{-\lambda_i}{s}\,\mathbf{x}_i$$

lies in both convex hulls. If the points in $P$ are labeled positive and those in $Q$ negative, no separator exists: $\mathbf{w}\cdot\mathbf{x}+b$ is an affine function, so its value at $\mathbf{p}$ is the same convex combination of its values at the points, which would have to be both $> 0$ (from $P$) and $< 0$ (from $Q$).

**a.** Three non-collinear points in the plane are affinely independent, so Lemma 1 with $d = 2$ applies. Concretely: if all labels are equal, any line with all points on one side works; otherwise one point has a label different from the other two, and a line parallel to the segment joining those two, placed between it and the odd point, separates them (it exists because the odd point is not on the line through the other two).

**b.** By Lemma 2 with $d = 2$, every set of 4 points in the plane has a labeling that cannot be realized. The two cases are: if the 4 points are in convex position, label the two ends of each diagonal alike (the XOR configuration), and the diagonals cross; if one point lies inside the triangle of the other three (or on it), label it differently from them.

**c.** Four non-coplanar points in space are affinely independent, so Lemma 1 with $d = 3$ applies. Concretely, the 3–1 labelings are handled by a plane parallel to the face of the tetrahedron opposite the odd vertex, and the 2–2 labelings by a plane between the two opposite edges, which lie on skew lines.

**d.** By Lemma 2 with $d = 3$, every set of 5 points in space has a non-separable labeling (e.g., for a triangular bipyramid, the two apexes positive and the three points of the middle triangle negative: the segment between the apexes crosses the triangle).

**e.** $N$ points in general position in $\mathbb{R}^{N-1}$ are affinely independent, so by Lemma 1 every labeling is realizable; $N+1$ points in $\mathbb{R}^{N-1}$ are $d+2$ points with $d = N-1$, so by Lemma 2 some labeling is not. Hence the VC dimension of linear separators in $\mathbb{R}^d$ is $d+1$.
