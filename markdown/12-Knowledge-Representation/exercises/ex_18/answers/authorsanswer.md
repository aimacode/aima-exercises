For quantities such as length and time, the conversion axioms such as

$$\mathit{Centimeters}(2.54 \times d) = \mathit{Inches}(d)$$

are absolutes that hold (with a few exceptions) for all time. The same is true for conversion axioms within a given currency; for example, $US{\$}(1)= US{\mbox{¢}}(100)$. When it comes to conversion *between* currencies, we make the simplifying assumption that at any given time $t$ there is a prevailing exchange rate:

$$T(\mathit{ExchangeRate}(UK\text{£}(1),US{\$}(1))= 1.55,t)$$

and the rate is reciprocal:

$$\mathit{ExchangeRate}(UK\text{£}(1),US{\$}(1)) = 1/\mathit{ExchangeRate}(US{\$}(1), UK\text{£}(1))\ .$$

What we cannot do, however, is write

$$T(UK\text{£}(1) = US{\$}(1.55),t)$$

thereby *equating* abstract amounts of money in different currencies. At any given moment, prevailing exchange rates across the world's currencies need not be consistent, and using equality across currencies would therefore introduce a *logical* inconsistency. Instead, exchange rates should be interpreted as indicating a willingness to exchange, perhaps with some commission; and exchange rate inconsistency is an opportunity for arbitrage. A more sophisticated model would include the entity offering the rate, limits on amounts and forms of payment, etc.
