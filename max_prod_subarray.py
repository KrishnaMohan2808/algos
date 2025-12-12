nums = list(map(int,input().split()))

max_product = nums[0]
curr_min = nums[0]
curr_max = nums[0]

for n in nums[1:]:  
    temp = curr_max
    curr_max = max(n, n * curr_max, n * curr_min)
    curr_min = min(n, n * temp, n * curr_min)
    max_product = max(max_product, curr_max)

print(max_product)
