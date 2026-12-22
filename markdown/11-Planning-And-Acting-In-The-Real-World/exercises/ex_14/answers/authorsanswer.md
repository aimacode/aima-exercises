The two actions can be represented as:

$$\begin{array}{l} \mathit{Action}(\mathit{Drink},\\ \quad \text{Effect: }\mathbf{when}~\lnot\mathit{D}{:}~\mathit{Cured})\ .\\ \mathit{Action}(\mathit{Medicate},\\ \quad \text{Effect: }\mathbf{when}~\mathit{D}{:}~\mathit{Cured} \land \mathbf{when}~\lnot\mathit{D}\land\lnot\mathit{Cured}{:}~\mathit{SideEffect})\ . \end{array}$$

The goal is $\mathit{Cured}\land\lnot\mathit{SideEffect}$.

The plan $[\mathit{Drink}, \mathit{Medicate}]$ solves the problem. To see this, note that the relevant possible worlds before executing the plan are $\{D, \lnot D\}$. After executing $\mathit{Drink}$ the worlds are $\{D, \lnot D\land\mathit{Cured}\}$ and after $\mathit{Medicate}$ they are $\{D\land\mathit{Cured}, \lnot D\land\mathit{Cured}\}$.
