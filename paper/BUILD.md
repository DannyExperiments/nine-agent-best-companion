# Manuscript build

Run from this directory with AMS-LaTeX and BibTeX available:

    latexmk -pdf -halt-on-error main.tex

For a cached Tectonic 0.17 build, point TEX_BUNDLE to the existing resource bundle:

    SOURCE_DATE_EPOCH=1795910400 tectonic -X compile --only-cached --bundle "$TEX_BUNDLE" main.tex

Build inputs are main.tex and references.bib. [Local build receipt](../receipts/pdf-build.txt)
