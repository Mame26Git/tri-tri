import sys
sys.setrecursionlimit(10000)

def tail(base, digits=30):
    def f(m):
        if m == 1: return 1
        res, p, t = m, 2, m
        while p * p <= t:
            if t % p == 0:
                while t % p == 0: t //= p
                res -= res // p
            p += 1
        if t > 1: res -= res // t
        return pow(base, f(res) + res, m)
    return str(f(10**digits)).zfill(digits)

print("Graham's Number (g_64)  :", tail(3, 30))
print("3 {Rayo(10^100)} 3      :", tail(3, 30))
print("Megiston (10 in circle) :", tail(10, 30))
print("Moser (2 in Megagon)    :", tail(2, 30))
