The pixels are $\Delta = 10\text{ cm}/512 \approx 0.195$ mm wide, the focal length is $f = 16$ cm, and the baseline is $b = 1$ m. For parallel optical axes, a point at depth $Z$ has disparity $d = fb/Z$ on the sensor, i.e., $fb/(Z\Delta)$ pixels; note that $fb/\Delta = 0.16\cdot 1/(0.1/512) = 819.2$ meter-pixels.

**a.** The largest disparity occurs for the nearest point, $Z = 16$ m:

$$d = \frac{fb}{Z} = \frac{0.16\text{ m}\cdot 1\text{ m}}{16\text{ m}} = 1\text{ cm} = \frac{10\text{ mm}}{0.195\text{ mm}} = 51.2\text{ pixels}\ .$$

**b.** Since $Z = fb/d$, a change of the disparity by $\delta d$ changes the depth by $\delta Z \approx (Z^2/(fb))\delta d$ in absolute value. With $\delta d$ equal to one pixel,

$$\delta Z \approx \frac{Z^2\Delta}{fb} = \frac{(16\text{ m})^2}{819.2\text{ m}} \approx 0.31\text{ m}\ ;$$

exactly, the depth for a disparity of $51.2 - 1 = 50.2$ pixels is $819.2/50.2 \approx 16.32$ m. Thus, at 16 m the distance resolution is about 0.3 m (31 to 32 cm, depending on whether the next pixel is counted toward the nearer or the farther side).

**c.** A disparity of one pixel corresponds to

$$Z = \frac{fb}{\Delta} = 819.2\text{ m}\ ;$$

beyond this distance the disparity is less than one pixel, and without subpixel matching all points farther than about 800 m are indistinguishable from points at infinity. Since the resolution grows with $Z^2$, at 800 m it is of the order of the depth, which shows that this system is suited to mapping terrain at short range (tens to a few hundred meters), unless the baseline is increased.
