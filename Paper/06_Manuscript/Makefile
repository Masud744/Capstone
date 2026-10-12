# Makefile for IEEE Two-Column Journal Manuscript
# Target: Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty

MAIN = main
TEX_ENGINE = pdflatex
BIB_ENGINE = bibtex
FLAGS = -interaction=nonstopmode -file-line-error

.PHONY: all clean distclean view count

all: $(MAIN).pdf

$(MAIN).pdf: $(MAIN).tex references.bib $(wildcard sections/*.tex)
	$(TEX_ENGINE) $(FLAGS) $(MAIN).tex
	$(BIB_ENGINE) $(MAIN)
	$(TEX_ENGINE) $(FLAGS) $(MAIN).tex
	$(TEX_ENGINE) $(FLAGS) $(MAIN).tex

clean:
	rm -f $(MAIN).aux $(MAIN).bbl $(MAIN).blg $(MAIN).log $(MAIN).out $(MAIN).toc $(MAIN).lof $(MAIN).lot sections/*.aux

distclean: clean
	rm -f $(MAIN).pdf

count:
	texcount -inc -total $(MAIN).tex
