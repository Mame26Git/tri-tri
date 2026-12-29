from decimal import Decimal, getcontext

def first_last(b, h, d=20):
    e = 1
    for _ in range(h - 1): e = b ** e
    getcontext().prec = len(str(e)) + d + 20
    x = Decimal(e) * (Decimal(b).ln() / Decimal(10).ln())
    first = str(Decimal(10) ** (x - int(x))).replace(".", "")[:d]

    m2, m5 = 2**d, 5**d
    f = lambda k, m: 1 if k == 0 or m == 1 else pow(b, f(k - 1, m//2 if m%2==0 else m//5*4) + (m//2 if m%2==0 else m//5*4), m)
    r2, r5 = (0 if b%2==0 else f(h, m2)), (0 if b%5==0 else f(h, m5))
    last = str((r2*m5*pow(m5,-1,m2) + r5*m2*pow(m2,-1,m5)) % (10**d)).zfill(d)
    print(f"{b}^^{h} -> First: {first} | Last: {last}")

first_last(4, 4, 20)
first_last(5, 5, 20)
