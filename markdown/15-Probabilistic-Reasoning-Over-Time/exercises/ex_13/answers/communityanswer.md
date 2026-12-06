The step to complete goes from

$$P(x_1 \mid z_1) = \alpha\, e^{-\frac{1}{2}\frac{(z_1-x_1)^2}{\sigma_z^2}}\, e^{-\frac{1}{2}\frac{(x_1-\mu_0)^2}{\sigma_0^2+\sigma_x^2}}$$

to the Gaussian form of the one-step update. Let $s=\sigma_0^2+\sigma_x^2$ (the variance of the prediction). The sum of the exponents is $-\frac{1}{2}Q$ with

$$Q = \frac{(z_1-x_1)^2}{\sigma_z^2} + \frac{(x_1-\mu_0)^2}{s} = \frac{s(x_1-z_1)^2 + \sigma_z^2(x_1-\mu_0)^2}{s\,\sigma_z^2}.$$

Expanding the numerator as a quadratic in $x_1$,

$$s(x_1-z_1)^2 + \sigma_z^2(x_1-\mu_0)^2 = (s+\sigma_z^2)\,x_1^2 - 2(s z_1 + \sigma_z^2\mu_0)\,x_1 + (s z_1^2 + \sigma_z^2\mu_0^2).$$

Completing the square, $ax_1^2+bx_1+c = a\left(x_1+\frac{b}{2a}\right)^2 + c - \frac{b^2}{4a}$, with $a = s+\sigma_z^2$ and $-\frac{b}{2a} = \frac{s z_1+\sigma_z^2\mu_0}{s+\sigma_z^2}$:

$$Q = \frac{s+\sigma_z^2}{s\,\sigma_z^2}\left(x_1 - \frac{s z_1+\sigma_z^2\mu_0}{s+\sigma_z^2}\right)^2 + \frac{c - b^2/(4a)}{s\,\sigma_z^2}.$$

The last term does not depend on $x_1$, so $e^{-\frac{1}{2}(\cdot)}$ of it is absorbed into $\alpha$. (For the record, $c-b^2/(4a) = s\sigma_z^2(z_1-\mu_0)^2/(s+\sigma_z^2)$, which gives the likelihood of $z_1$.) Hence

$$P(x_1 \mid z_1) = \alpha\, \exp\left(-\frac{1}{2}\, \frac{\left(x_1 - \dfrac{(\sigma_0^2+\sigma_x^2)z_1+\sigma_z^2\mu_0}{\sigma_0^2+\sigma_x^2+\sigma_z^2}\right)^2}{(\sigma_0^2+\sigma_x^2)\sigma_z^2/(\sigma_0^2+\sigma_x^2+\sigma_z^2)}\right),$$

a Gaussian with mean $\mu_1 = \frac{(\sigma_0^2+\sigma_x^2)z_1+\sigma_z^2\mu_0}{\sigma_0^2+\sigma_x^2+\sigma_z^2}$ and variance $\sigma_1^2 = \frac{(\sigma_0^2+\sigma_x^2)\sigma_z^2}{\sigma_0^2+\sigma_x^2+\sigma_z^2}$, which is the equation in the book.
