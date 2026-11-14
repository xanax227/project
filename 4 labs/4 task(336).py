import sys

for line in sys.stdin:
    s = line.strip()
    if not s:
        continue
    result = []
    for char in s:
        digit = int(char)
        if digit > 5:
            digit = digit // 2
            if digit % 2 != 0:
                result.append(str(digit))
    print("".join(result))