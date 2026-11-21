list1 = list(map(int, input().split()))
list2 = list(map(int, input().split()))

common = []
for x in list1:
  if x in list2 and x not in common:
    common.append(x)

digits = []
for num in common:
  for d in str(abs(num)):
    if d not in digits:
      digits.append(d)

print(len(digits))