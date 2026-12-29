import math

# 1. Exact calculation (safe up to n = 10)
n = 150
exact_val = math.factorial(math.factorial(n))
print(f"({n}!)! has {len(str(exact_val))} digits")

# 2. Digit count & leading digits for larger n (e.g., n = 12)
n_large = 151
inner = math.factorial(n_large)
# log10(k!) = lgamma(k + 1) / ln(10)
log10_val = math.lgamma(inner + 1) / math.log(10)

total_digits = int(log10_val) + 1
leading_digits = int(10**(log10_val - int(log10_val)) * 10**14)

print(f"({n_large}!)! starts with {leading_digits}... and has {total_digits:,} digits")
