# aima-exercises [![license](https://img.shields.io/github/license/aimacode/aima-exercises)](LICENSE.md)

Exercises for the book *[Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu)*, online at [aimacode.github.io/aima-exercises](https://aimacode.github.io/aima-exercises/), with the answers of the community.

The 4th edition has no exercises in print: it cites them by names such as Exercise 6.NARY, which the search box of the site accepts.
The exercises are arranged by the 26 chapters of the 3rd edition, as in the LaTeX sources, and also by the 28 chapters of the 4th edition ([/4e/](https://aimacode.github.io/aima-exercises/4e/)), with the [list of the names](https://aimacode.github.io/aima-exercises/4e/names/) that the 4th edition cites.

## Installation

The site is built by GitHub Pages from `master`; to build it locally, with the same `github-pages` gem, install Ruby and Bundler and run

```shell
bundle install
bundle exec jekyll serve
```

then open http://localhost:4000/aima-exercises/.

## Structure

- `latex/`: the LaTeX sources of the exercises, one file per chapter of the 3rd edition, with the US and the international variants.
- `markdown/<n>-<chapter>/`: one chapter of the 3rd edition, with its page `index.md` and one folder `exercises/ex_<k>/` per exercise: `question.md` (the text, included as HTML), `index.md` (its page) and `answers/communityanswer.md` (the answer, when there is one).
- `markdown/4e-*.md`, `_includes/toc4e.html`, `_data/`: the pages of the 4th edition, generated.
- `figures/`: the figures of the exercises; `crossref.json`: the numbers that the references of the exercises show (figures, sections, pages, exercises, papers).
- `tools/`: `chapter_pages.py` keeps the exercise pages, the chapter pages, the question bank and the exercise references consistent with the folders and `latex/`; `fourth_edition.py` builds the pages of the 4th edition from `tools/names4e.json`. Run both, in this order, after adding or moving an exercise.

## Contributing

Answers and fixes are welcome as pull requests: an answer goes in `answers/communityanswer.md` of its exercise, in Markdown with LaTeX math between `$` signs.

## Authors

In order of the lines they wrote in the current files: [Sachin Chopra](https://github.com/sachin10101998), [Donato Meoli](https://github.com/dmeoli), [Nalin Chhibber](https://github.com/Nalinc); see also [all the contributors](https://github.com/aimacode/aima-exercises/graphs/contributors).

## Other aimacode projects

[`aima-python`](https://github.com/aimacode/aima-python) · [`aima-java`](https://github.com/aimacode/aima-java) · [`aima-csharp`](https://github.com/aimacode/aima-csharp) · [`aima-scala`](https://github.com/aimacode/aima-scala) · [`aima-julia`](https://github.com/aimacode/aima-julia) · [`aima-lisp`](https://github.com/aimacode/aima-lisp) · [`aima-javascript`](https://github.com/aimacode/aima-javascript) · [`aima-pseudocode`](https://github.com/aimacode/aima-pseudocode) · [`aima-data`](https://github.com/aimacode/aima-data) · [`aima-glossary`](https://github.com/aimacode/aima-glossary)
