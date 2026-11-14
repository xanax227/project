lst = list(map(int, input().split()))

idx = 2  

while lst:
    if idx >= len(lst):
        idx = idx % len(lst)
    
    lst.pop(idx)
    
    print(lst)