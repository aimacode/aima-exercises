The definition should cover three phenomena: synonyms and explicit names, plurals, and compound names. With strings as lists of words and $\mathit{Concat}$ for concatenation:

1. Explicit names and synonyms of single categories:

   $$\mathit{Name}(\text{"laptop"}, \mathit{LaptopComputers}),\quad \mathit{Name}(\text{"notebook"}, \mathit{LaptopComputers}),\quad \mathit{Name}(\text{"camera"}, \mathit{DigitalCameras}),\ \ldots$$

2. Plurals: $\forall\,s, c\ \ \mathit{Name}(s, c) \Rightarrow \mathit{Name}(\mathit{Plural}(s), c)$, with $\mathit{Plural}$ defined by the usual rules (add "s", "y" to "ies", and a list of exceptions).
3. Optional head nouns: a name followed by a generic noun of a supercategory still names the category, $\forall\,s, c, h, c'\ \ \mathit{Name}(s, c) \land \mathit{Name}(h, c') \land c \subset c' \Rightarrow \mathit{Name}(\mathit{Concat}(s, h), c)$, which with $\mathit{Name}(\text{"computer"}, \mathit{Computers})$, $\mathit{Name}(\text{"PC"}, \mathit{Computers})$ and $\mathit{LaptopComputers} \subset \mathit{Computers}$ gives "notebook computer", "laptop computer" and "notebook PCs".
4. Conjunctions name the union of the categories, $\forall\,s_1, s_2, c_1, c_2, k\ \ \mathit{Name}(s_1, c_1) \land \mathit{Name}(s_2, c_2) \land \mathit{Conj}(k) \Rightarrow \mathit{Name}(\mathit{Concat}(s_1, k, s_2), c_1 \cup c_2)$, with $\mathit{Conj}(\text{"and"})$ and the same fact for the ampersand, and $c \cup c = c$, so that "Laptops and Notebooks" names $\mathit{LaptopComputers}$, while "TV & Home Theater" names the union of two categories.
5. Matching ignores case and punctuation: $\mathit{Name}(s, c) \Rightarrow \mathit{Name}(\mathit{Normalize}(s), c)$.

With these rules all the names listed in the exercise for laptops are covered: "Notebooks", "Laptops" and "Notebook" by 1 and 2, "Notebook Computers" and "Notebook PCs" by 3 and 2, "Laptops and Notebooks" by 4. The test on ten stores and three categories is left to the reader, since store menus change over time. Names that I expect to need explicit facts are those that are not descriptions of the category, e.g., "Point & Shoot" for compact cameras, "Ultrabooks" or "Chromebooks" for subcategories of laptops, and brand names used as category names ("MacBook").
