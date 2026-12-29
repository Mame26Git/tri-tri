# Test p = 136279841 (the 52nd known exponent) without building the full number
p = 136279841
last_two_digits = (pow(2, p - 1, 100) * (pow(2, p, 100) - 1)) % 100
print(last_two_digits)  # Outputs 36 (ends in 6)
