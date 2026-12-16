# Writing a paper with git and GitHub instead of Overleaf

**Paper (latest version):** [paper.pdf](https://github.com/wences999/ditch-overleaf/releases/latest/download/paper.pdf)

A short document written entirely with git and GitHub by Guillermo Wenceslao Zarate Segura.
Every commit triggers a GitHub Action that generates the figure, compiles the LaTeX source and
publishes the PDF at the link above.

- `paper/`: LaTeX source (`main.tex` and `sections/`)
- `shared/`: bibliography and the script that draws the figure
- `.github/workflows/build.yml`: the Action that compiles and publishes the PDF
