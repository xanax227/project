def check_num(nums, n):
    return n in nums

nums = list(map(int, input().split()))
n = int(input())
print(check_num(nums, n))