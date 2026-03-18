import subprocess
import sys
import os
import difflib


def run_test(i):
    juego_file = f"juegoPrueba{i}.j"
    expected_file = f"test{i}.out"

    if not os.path.exists(juego_file) or not os.path.exists(expected_file):
        print(f"Test {i}: SKIP (archivos no encontrados)")
        return False

    proc = subprocess.run(
        [sys.executable, 'g.py', juego_file],
        capture_output=True,
        text=True
    )

    output_lines = proc.stdout.splitlines()

    def read_expected(path):
        for enc in ('utf-8', 'utf-8-sig', 'utf-16', 'utf-16-le', 'latin-1'):
            try:
                with open(path, encoding=enc) as f:
                    lines = f.read().splitlines()
                return [line.lstrip('\ufeff\ufffe') for line in lines]
            except (UnicodeDecodeError, LookupError):
                continue
        raise ValueError(f"No se pudo decodificar {path}")

    expected_lines = read_expected(expected_file)

    if output_lines == expected_lines:
        print(f"Test {i}: PASS")
        return True
    else:
        print(f"Test {i}: FAIL")
        for line in difflib.unified_diff(
            expected_lines, output_lines,
            fromfile='expected', tofile='output', lineterm=''
        ):
            print(line)
        return False


def main():
    total = 0
    passed = 0
    for i in range(1, 7):
        total += 1
        if run_test(i):
            passed += 1
    print(f"\nResumen: {passed}/{total} tests pasados.")

if __name__ == '__main__':
    main()
