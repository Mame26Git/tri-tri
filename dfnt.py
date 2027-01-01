from decimal import Decimal, getcontext
import math

# Need > 530 digits of precision so fractional part stays accurate after subtracting a 266-digit integer
getcontext().prec = 2147483647

n = 150
k = Decimal(math.factorial(n))
ln_k = k.ln()
pi = Decimal(str(math.pi))
ln_10 = Decimal(10).ln()

# Stirling's series up to 1/(12k)
log10_val = (k * ln_k - k + Decimal('0.5') * ((Decimal(2) * pi).ln() + ln_k) + Decimal(1)/(Decimal(12) * k)) / ln_10

total_digits = int(log10_val) + 1
frac_part = log10_val - int(log10_val)
leading_digits = int((Decimal(10) ** frac_part) * Decimal(10**14))

# Exact trailing zeros via Legendre's formula: (150! - sum_of_base5_digits(150!)) / 4
trailing_zeros = (k - Decimal(150)) // Decimal(4)

print(f"Starts with:    {leading_digits}...")
print(f"Total digits:   {total_digits}")
print(f"Trailing zeros: {trailing_zeros}")
