n = int(input())
arr = list(map(int, input().split()))

for i in range(n):
    mini = float("inf")
    idx = 0
    for j in range(i,n):
        if arr[j] < mini:
            mini = arr[j]
            idx = j
    arr[i], arr[idx] = arr[idx], arr[i]
print(arr)