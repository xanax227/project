line = input()
numbers = line.split()

for i in range(len(numbers)):
    numbers[i] = int(numbers[i])

result = []

for i in range(len(numbers)):
    count = 0
    for j in range(len(numbers)):
        if numbers[i] == numbers[j]:
            count = count + 1
            
    if count > 1:
        if numbers[i] not in result:
            result.append(numbers[i])

result.sort()

for i in range(len(result)):
    print(result[i], end=' ')
print()