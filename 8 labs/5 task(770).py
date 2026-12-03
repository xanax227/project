from pathlib import Path


def read_lines(filename):
    path = Path(__file__).resolve().parent / filename
    if not path.exists():
        path.write_text('Python\nRuby\nC++\nC\nJava\nGO\n', encoding='utf-8')
    with open(path, encoding='utf-8') as f:
        return [line.rstrip('\r\n') for line in f]


print(read_lines('input.txt'))