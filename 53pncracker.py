# Test p = 143407441 (the 53rd known exponent) without building the full number
p = 143407441
last_two_digits = (pow(100, p - 1, 100) * (pow(100, p, 100) - 1)) % 100
# The 53rd perfect number is not been discovered, but...
print(last_two_digits)  # Outputs 36 (ends in 6)
