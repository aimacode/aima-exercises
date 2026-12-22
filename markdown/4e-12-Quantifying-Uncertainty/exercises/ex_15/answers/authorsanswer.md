Let $C_i$ denote the event that coin $i$ was chosen. Using Bayes' rule, we have that

$$P(C_3 \,|\, HHT) = \frac{P(HHT \,|\, C_3) P(C_3)}{P(HHT)} = \frac{P(HHT \,|\, C_3) P(C_3)}{\sum_{i=1}^3 P(HHT \,|\, C_i) P(C_i)} = \frac{P(HHT \,|\, C_3)}{\sum_{i=1}^3 P(HHT \,|\, C_i)}\ ,$$

where the final equality follows from the fact that $P(C_i) = 1/3$ for each $i$. Substituting in the values from the problem, we obtain

$$P(C_3 \,|\, HHT) = \frac{\frac{3}{4} \cdot \frac{3}{4} \cdot \frac{1}{4}}{\frac{1}{2} \cdot \frac{1}{2} \cdot \frac{1}{2} + \frac{1}{4} \cdot \frac{1}{4} \cdot \frac{3}{4} + \frac{3}{4} \cdot \frac{3}{4} \cdot \frac{1}{4}} = \frac{\frac{9}{64}}{\frac{1}{8} + \frac{3}{64} + \frac{9}{64}} = \frac{9}{20} .$$
