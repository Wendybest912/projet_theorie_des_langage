G ?= tests/g1.txt
M ?= tests/m1.txt

.PHONY: run test interface rapport

run:
	python3 src/main.py $(G) $(M)

# le "-" evite que make s arrete sur les exemples en echec (g3, g7)
test:
	-@for i in 1 2 3 4 5 6 7 8 9; do echo "===== g$$i / m$$i"; python3 src/main.py tests/g$$i.txt tests/m$$i.txt; done; true

interface:
	python3 src/interface.py

rapport:
	pdflatex rapport.tex
	pdflatex rapport.tex
