

A complete solution to the problem of
inexact matches to the buyer’s description in shopping is very difficult
and requires a full array of natural language processing and information
retrieval techniques. (See Chapters <a class="chapterRef" title="" href="{{site.baseurl}}/nlp-communicating-exercises/">nlp1-chapter</a>
and <a class="chapterRef" title="" href="{{site.baseurl}}/nlp-english-exercises/">nlp-english-chapter</a>.) One small step is to allow the user to
specify minimum and maximum values for various attributes. The buyer
must use the following grammar for product descriptions:<br>

$$
\begin{array}{lll}
{\mathit{Description}} & \;\rightarrow\; & {\mathit{Category}} \; [{\mathit{Connector}} \; {\mathit{Modifier}}]* \\
{\mathit{Connector}} & \;\rightarrow\; & \mbox{“}with\mbox{”} \mid\; \mbox{“}and\mbox{”} \mid\; \mbox{“},\mbox{”} \\
{\mathit{Modifier}} & \;\rightarrow\; & {\mathit{Attribute}} \mid\; {\mathit{Attribute}} \; {\mathit{Op}} \; {\mathit{Value}} \\
{\mathit{Op}} & \;\rightarrow\; & \mbox{“}=\mbox{”} \mid\; \mbox{“}\gt\mbox{”} \mid\; \mbox{“}\lt\mbox{”}
\end{array}
$$

Here, ${\mathit{Category}}$ names a product category, ${\mathit{Attribute}}$ is some
feature such as “CPU” or “price,” and ${\mathit{Value}}$ is the target value
for the attribute. So the query “computer with at least a 2.5 GHz CPU
for under \$500” must be re-expressed as “computer with CPU $>$ 2.5 GHz
and price $<$ \$500.” Implement a shopping agent that accepts descriptions
in this language.
