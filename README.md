# aima-exercises [![license](https://img.shields.io/github/license/aimacode/aima-exercises)](LICENSE.md)

Exercises for the book *[Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu)*, online at [aimacode.github.io/aima-exercises](https://aimacode.github.io/aima-exercises/), with the answers of the community and, for the odd-numbered exercises of each chapter of the 4th edition, the solutions of the authors; a badge next to each exercise says which answers it has.

The 4th edition has no exercises in print: it cites them by names such as Exercise 6.NARY, which the search box of the site accepts.
The exercises are arranged by the 26 chapters of the 3rd edition, as in the LaTeX sources, and also by the 28 chapters of the 4th edition, which adds the exercises of the authors that are new in it ([/4e/](https://aimacode.github.io/aima-exercises/4e/)), with the [list of the names](https://aimacode.github.io/aima-exercises/4e/names/) that the 4th edition and the authors give them.

## Installation

The site is built by GitHub Pages from `master`; to build it locally, with the same `github-pages` gem, install Ruby and Bundler and run

```shell
bundle install
bundle exec jekyll serve
```

then open http://localhost:4000/aima-exercises/.

## Structure

- `latex/`: the LaTeX sources of the exercises, one file per chapter of the 3rd edition, with the US and the international variants; `latex/4e/` has the questions new in the 4th edition, one file per chapter named as the authors' source (`bayes-nets-exercises.tex` for chapter 13), `latex/4e/changed/` the 4th-edition text of the published exercises that the 4th edition rewords, and `latex/figures/` the figures of all of them.
- `markdown/<n>-<chapter>/`: one chapter of the 3rd edition, with its page `index.md` and one folder `exercises/ex_<k>/` per exercise: `question.md` (the text, included as HTML), `index.md` (its page) and `answers/authorsanswer.md` (the solution of the authors, for the odd-numbered exercises of each chapter of the 4th edition), `answers/communityanswer.md` (the answer of the community, when there is one), and `question4e.md` when the 4th edition states the exercise differently.
- `markdown/4e-<n>-<chapter>/`: the exercises new in chapter `<n>` of the 4th edition, in the same layout, named as the authors name them (Exercise 21.SOFG).
- `markdown/4e-*.md`, `_includes/toc4e.html`, `_data/`: the pages of the 4th edition, generated.
- `figures/`: the figures of the exercises; `crossref.json`: the numbers that the references of the exercises show (figures, sections, pages, exercises, papers).
- `tools/`: the scripts that regenerate the pages after an exercise is added or moved: `tex2site.py` turns `latex/4e/` into the pages and figures of the new exercises (and `latex/4e/changed/` into the `question4e.md` files), `inline_figures.py` shows on each question the figures it cites, then `chapter_pages.py` and `fourth_edition.py` update the chapter pages and their READMEs.

## Contributing

Answers are welcome: the *Submit on GitHub* button at the bottom of each exercise page opens an issue form, and a workflow turns the issue into a pull request that adds `answers/answer-<username>.md` to the exercise. Fixes, and changes to `answers/communityanswer.md`, are welcome as pull requests; answers are in Markdown with LaTeX math between `$` signs (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## Authors

In order of the lines they wrote in the current files: [Donato Meoli](https://github.com/dmeoli), [Peter Norvig](https://github.com/norvig), [Nalin Chhibber](https://github.com/Nalinc), [Sachin Chopra](https://github.com/sachin10101998); see also [all the contributors](https://github.com/aimacode/aima-exercises/graphs/contributors).

## Other aimacode projects

[`aima-python`](https://github.com/aimacode/aima-python) · [`aima-java`](https://github.com/aimacode/aima-java) · [`aima-csharp`](https://github.com/aimacode/aima-csharp) · [`aima-scala`](https://github.com/aimacode/aima-scala) · [`aima-julia`](https://github.com/aimacode/aima-julia) · [`aima-lisp`](https://github.com/aimacode/aima-lisp) · [`aima-javascript`](https://github.com/aimacode/aima-javascript) · [`aima-pseudocode`](https://github.com/aimacode/aima-pseudocode) · [`aima-data`](https://github.com/aimacode/aima-data) · [`aima-glossary`](https://github.com/aimacode/aima-glossary)
