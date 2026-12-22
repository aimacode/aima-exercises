Let the probabilities be as follows:

$$\begin{array}{ccc|c} x & y & z & P(x,y,z) \\ F & F & F & a \\ F & F & T & b \\ F & T & F & c \\ F & T & T & d \\ T & F & F & e \\ T & F & T & f \\ T & T & F & g \\ T & T & T & h \end{array}$$

Conditional independence asserts that

$$\mathbf{P}(X,Y\,|\, Z) = \mathbf{P}(X\,|\, Z)\mathbf{P}(Y\,|\, Z)$$

which we can rewrite in terms of the joint distribution using the definition of conditional probability and marginals:

$$\begin{aligned} \frac{\mathbf{P}(X,Y,Z)}{\mathbf{P}(Z)} &= \frac{\mathbf{P}(X,Z)}{\mathbf{P}(Z)}\cdot \frac{\mathbf{P}(Y,Z)}{\mathbf{P}(Z)} \\ \mathbf{P}(X,Y,Z) &= \frac{\mathbf{P}(X,Z)\mathbf{P}(Y,Z)}{\mathbf{P}(Z)} = \frac{\left(\sum_y \mathbf{P}(X,y,Z)\right) \left(\sum_x \mathbf{P}(x,Y,Z)\right)}{\sum_{x,y}\mathbf{P}(x,y,Z)} \ . \end{aligned}$$

Now we instantiate $X,Y,Z$ in all 8 ways to obtain the following 8 equations:

$$\begin{aligned} a &= (a+c)(a+e)/(a+c+e+g) \mbox{ or } ag=ce\\ b &= (b+d)(b+f)/(b+d+f+h) \mbox{ or } bh=df\\ c &= (a+c)(c+g)/(a+c+e+g) \mbox{ or } ce=ag\\ d &= (b+d)(d+h)/(b+d+f+h) \mbox{ or } df=bh\\ e &= (e+g)(a+e)/(a+c+e+g) \mbox{ or } ce=ag\\ f &= (f+h)(b+f)/(b+d+f+h) \mbox{ or } df=bh\\ g &= (e+g)(c+g)/(a+c+e+g) \mbox{ or } ag=ce\\ h &= (f+h)(d+h)/(b+d+f+h) \mbox{ or } bh=df\ . \end{aligned}$$

Thus, there are only 2 nonredundant equations, $ag= ce$ and $bh= df$. This is what we would expect: the general distribution requires $8-1= 7$ parameters, whereas the Bayes net with $Z$ as root and $X$ and $Y$ as conditionally independent children requires 1 parameter for $Z$ and 2 each for $X$ and $Y$, or 5 in all. Hence the conditional independence assertion removes two degrees of freedom.
