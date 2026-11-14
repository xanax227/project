data = input().split()
n = int(data[0])

lines = data[1:]

max_len = 0
for i in range(n):
    if len(lines[i]) > max_len:
        max_len = len(lines[i])

for i in range(n):
    if len(lines[i]) == max_len:
        print(i + 1)