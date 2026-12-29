# Test p = 143407441 (the 53rd known exponent) without building the full number
p = 143407441
digits = 100
mod = 10**digits


last_digits = (pow(2, p - 1, mod) * (pow(2, p, mod) - 1)) % mod
# The 53rd perfect number is not been discovered, but...
print(str(last_digits).zfill(digits))
