**a.** &emsp;(i) $$\begin{aligned} & P(F= \mathit{true} \,|\, R = \mathit{true}, C= \mathit{none}, W= \mathit{true}) \\ &= \frac{P(R = \mathit{true}, C= \mathit{none}, W= \mathit{true} \,|\, F= \mathit{true})~P(F= \mathit{true})}{P(R = \mathit{true}, C= \mathit{none}, W= \mathit{true})} \\ &= \frac{P(R = \mathit{true} \,|\, F= \mathit{true})~P(C= \mathit{none} \,|\, F= \mathit{true})~ P(W= \mathit{true} \,|\, F= \mathit{true})~P(F= \mathit{true})}{\sum_f P(R = \mathit{true} \,|\, f)~P(C= \mathit{none} \,|\, f)~P(W= \mathit{true} \,|\, f)~P(f)} \\ &= \frac{.1 \times .3 \times .2 \times .1}{.1 \times .3 \times .2 \times .1 + .4 \times .7 \times .5 \times .9} \\ &\approx .005\ . \end{aligned}$$

&emsp;(ii) $$\begin{aligned} & P(F= \mathit{true} \,|\, R = \mathit{false}, C= \mathit{lots}, W= \mathit{false}) \\ &= \frac{P(R = \mathit{false} \,|\, F= \mathit{true})~P(C= \mathit{lots} \,|\, F= \mathit{true})~ P(W= \mathit{false} \,|\, F= \mathit{true})~P(F= \mathit{true})}{\sum_f P(R = \mathit{false} \,|\, f)~P(C= \mathit{lots} \,|\, f)~P(W= \mathit{false} \,|\, f)~P(f)} \\ &= \frac{.9 \times .3 \times .8 \times .1}{.9 \times .3 \times .8 \times .1 + .6 \times .1 \times .5 \times .9} \\ &\approx .44\ . \end{aligned}$$

&emsp;(iii) $$\begin{aligned} & P(F= \mathit{true} \,|\, R = \mathit{true}, C= \mathit{some}, W= \mathit{false}) \\ &= \frac{P(R = \mathit{true} \,|\, F= \mathit{true})~P(C= \mathit{some} \,|\, F= \mathit{true})~ P(W= \mathit{false} \,|\, F= \mathit{true})~P(F= \mathit{true})}{\sum_f P(R = \mathit{true} \,|\, f)~P(C= \mathit{some} \,|\, f)~P(W= \mathit{false} \,|\, f)~P(f)} \\ &= \frac{.1 \times .4 \times .8 \times .1}{.1 \times .4 \times .8 \times .1 + .4 \times .2 \times .5 \times .9} \\ &\approx .08\ . \end{aligned}$$

**b.** &emsp;(i) $\mathbf{P}(R) = \sum_f \mathbf{P}(R\,|\, f) P(f)$.

&emsp;(ii) $\frac{\sum_f P(f) P(R \,|\, f) P(C \,|\, f) P(W \,|\, f)}{\sum_f P(f) P(W \,|\, f) P(C \,|\, f)}$.

&emsp;(iii) $\mathbf{P}(R \,|\, F) \mathbf{P}(C \,|\, F) \mathbf{P}(W \,|\, F)$.

**c.** The assumptions of the model, that $W$, $C$, $R$ are independent given $F$, are unrealistic; wind and rain are not independent and might each reduce the likelihood of catching fish (for only the seasoned anglers would be likely to stay out in such conditions). Also, having a good day fishing is an effect and not a cause of whether it is windy, one catches any fish, and whether it is rainy.
