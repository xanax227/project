from pathlib import Path


def get_file_size(filename):
    path = Path(__file__).resolve().parent / filename
    if not path.is_file():
        raise TypeError('not file')
    return f'{filename} {path.stat().st_size} Bytes'


for name in ('f1.py', 'input.txt', '14.py'):
    try:
        print(get_file_size(name))
    except TypeError as exc:
        print(f'TypeError: {exc}')