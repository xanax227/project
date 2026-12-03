def add_numbers(a: int, b: int) -> int:
    return a + b


a, b = map(int, input().split())
print(add_numbers(a, b))