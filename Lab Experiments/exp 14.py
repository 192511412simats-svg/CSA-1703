def alphabeta(d, n, maxp, a, b):
    if d == 3:
        return v[n]

    if maxp:
        best = -999
        for i in range(2):
            best = max(best, alphabeta(d+1, n*2+i, False, a, b))
            a = max(a, best)
            if b <= a:
                break
        return best

    else:
        best = 999
        for i in range(2):
            best = min(best, alphabeta(d+1, n*2+i, True, a, b))
            b = min(b, best)
            if b <= a:
                break
        return best

v = [3, 5, 6, 9, 1, 2, 0, -1]
print("Optimal value:", alphabeta(0, 0, True, -999, 999))
