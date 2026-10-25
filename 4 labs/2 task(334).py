
n = int(input())

pinguins = [
    "   _~_   ",
    "  (o o)  ",
    " /  V  \\ ",
    "/(  {}  )\\",
    "  ^^ ^^  "
]

for line in pinguins:
    for i in range(1, n + 1):
        print(line.format(i) if "{}" in line else line, end=" ")
    print()
