# Q1. Given a 7 character string with each character being 0-9 or #.

t = int(input())
for _ in range(t):
    s = input()
    N = int(input())

    summ = 0
    hash_pos = []

    # Calculate sum and positions of '#'
    for idx, ch in enumerate(s):
        if ch != "#":
            summ += int(ch)
        else:
            hash_pos.append(idx)

    n = N - summ
    c = len(hash_pos)

    ans = []

    def backtrack(pos, remaining, curr):
        # Pruning
        if remaining < 0 or remaining > 9 * (c - pos):
            return

        if pos == c:
            if remaining == 0:
                ans.append(curr[:])
            return

        for i in range(10):
            curr.append(str(i))
            backtrack(pos + 1, remaining - i, curr)
            curr.pop()

    backtrack(0, n, [])

    res = []
    for digits in ans:
        s_list = list(s)
        for idx, d in zip(hash_pos, digits):
            s_list[idx] = d
        res.append("".join(s_list))

    print(res)
