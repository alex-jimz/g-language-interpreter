ANTLR4 ?= antlr4
LANG = Python3
GRAMMAR = g.g4
GEN_DIR = .

PYTHON = python3
SCRIPT = g.py

# Fitxers generats
LEXER = $(GEN_DIR)/gLexer.py
PARSER = $(GEN_DIR)/gParser.py
VISITOR = $(GEN_DIR)/gVisitor.py
LISTENER = $(GEN_DIR)/gListener.py

.PHONY: all gen clean run

all: gen

gen: $(GRAMMAR)
	$(ANTLR4) -Dlanguage=$(LANG) -visitor $(GRAMMAR)

clean:
	-rm -f $(LEXER) $(PARSER) $(VISITOR) $(LISTENER)
	-rm -f *.interp *.tokens

