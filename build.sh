#!/usr/bin/env bash
# ./build.sh            -> documents listed in documents.txt
# ./build.sh thesis     -> only the thesis
# PDFs go to build/<document>.pdf (not under version control).
set -euo pipefail
cd "$(dirname "$0")"
if [ $# -eq 0 ]; then set -- $(grep -v '^#' documents.txt); fi
python3 shared/figures/make_figures.py
mkdir -p build
status=0
for d in "$@"; do
  if latexmk -pdf -interaction=nonstopmode -halt-on-error -cd "$d/main.tex" > "build/$d.log" 2>&1; then
    cp "$d/main.pdf" "build/$d.pdf"; echo "OK   $d -> build/$d.pdf"
  else
    echo "FAIL $d (see build/$d.log)"; status=1
  fi
done
exit $status
