nums = list(map(int,input().split()))

max_sum = float('-inf')
summ = 0
for num in nums:
    summ += num
    max_sum = max(max_sum, summ)
    if summ < 0:
        summ = 0

print(max_sum)
