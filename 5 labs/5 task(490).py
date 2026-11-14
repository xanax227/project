data = input().split()
nums = []
for x in data:
    nums.append(int(x))

k = int(input())

n = len(nums)
k = k % n

def reverse(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1

reverse(nums, 0, n - 1)
reverse(nums, 0, k - 1)
reverse(nums, k, n - 1)

for i in range(n):
    print(nums[i], end=' ')
print()