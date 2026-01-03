from functools import lru_cache

a,b = map(int,input().split())

def consicutive_digits(x):
    if x<0:
        return 0
    s = str(x)
    
    @lru_cache(None)
    def solve(idx,tight,prev,started):
        
    
        if idx == len(s):
            return 1
        ans = 0
        limit = int(s[idx]) if tight else 9
        
        for d in range(limit + 1):
            if not started:
                if d == 0:
                    ans += solve(idx+1,tight and (d==limit),-1,False)
                else:
                   
                    ans += solve(idx+1, tight and (d==limit), d, True)

            else:
                 if d!= prev:
                     
                    ans += solve(idx+1,tight and (d==limit), d, True)

        return ans
    return solve(0,True,-1,False)
    

print(consicutive_digits(b) - consicutive_digits(a-1))

    