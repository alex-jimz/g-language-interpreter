import sys
from antlr4 import *
from gLexer import gLexer
from gParser import gParser
from eval_visitor import EvalVisitor

def repl():
    visitor = EvalVisitor()
    while True:
        try:
            line = input('> ')
            if line.strip().lower() in ('exit', 'quit'):
                print("See you soon!")
                break
            if not line.strip():
                continue

            char_stream = InputStream(line + '\n')
            lexer = gLexer(char_stream)
            tokens = CommonTokenStream(lexer)
            parser = gParser(tokens)

            tree = parser.line()
            result = visitor.visit(tree)

            if result is not None:
                print(visitor.format_result(result))

        except Exception as e:
            print(f"Error: {e}")

def main(argv):
    if len(argv) < 2:
        print("Modo interactivo (REPL). Teclea 'exit' o 'quit' para salir.")
        repl()
    else:
        input_stream = FileStream(argv[1], encoding='utf-8')
        lexer = gLexer(input_stream)
        tokens = CommonTokenStream(lexer)
        parser = gParser(tokens)
        tree = parser.prog()
        visitor = EvalVisitor()
        visitor.visit(tree)

if __name__ == '__main__':
    main(sys.argv)
