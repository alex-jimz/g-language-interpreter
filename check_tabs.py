import sys
import os

FILES = ["g.py", "eval_visitor.py", "test_runner.py"]

def check_file(path):
    has_tabs = False
    with open(path, encoding="utf-8", errors="replace") as f:
        for n, line in enumerate(f, start=1):
            if "\t" in line:
                if not has_tabs:
                    print(f"\n>>> {path}: caracteres TAB detectados:")
                    has_tabs = True
                print(f"  Línea {n}: {repr(line.rstrip())}")
    if not has_tabs:
        print(f"{path}: OK (no tabs)")

def main():
    for fname in FILES:
        if not os.path.isfile(fname):
            print(f"{fname}: NO ENCONTRADO")
        else:
            check_file(fname)

if __name__ == "__main__":
    main()
