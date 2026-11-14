nums = input().split()
k = input()

positions = []
for i in range(len(nums)):
    if nums[i] == k:
        positions.append(str(i + 1))

if positions:
    print(" ".join(positions))
else:
    print("None")