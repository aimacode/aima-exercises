Here is an initial sketch of one approach. (Others are possible.) A given object to be purchased may *require* some additional parts (e.g., batteries) to be functional, and there may also be *optional* extras. We can represent requirements as a relation between an individual object and a class of objects, qualified by the number of objects required:

$$\forall\,x\; x\in \mathit{Coolpix995DigitalCamera} \Rightarrow \mathit{Requires}(x,\mathit{AABattery},4)\ .$$

We also need to know that a particular object is compatible, i.e., fills a given role appropriately. For example,

$$\begin{array}{lll} \forall\,x,y\; x\in \mathit{Coolpix995DigitalCamera} \land y\in \mathit{DuracellAABattery} 	\\ \qquad \Rightarrow Compatible(y,x,AABattery) \end{array}$$

Then it is relatively easy to test whether the set of ordered objects contains compatible required objects for each object.
