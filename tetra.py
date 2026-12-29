import sys
from decimal import Decimal, getcontext

# Increase Python's integer-to-string conversion limit for giant exponents
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

def get_first_digits(base, height, num_digits):
    """Calculates the first `num_digits` of base ^^ height."""
    # Build the power tower up to (height - 1)
    exp = 1
    for _ in range(height - 1):
        exp = base ** exp

    # Precision needs to cover the exponent's digits + requested output digits
    exp_digits = len(str(exp))
    getcontext().prec = exp_digits + num_digits + 25

    x = Decimal(exp) * (Decimal(base).ln() / Decimal(10).ln())
    frac = x - int(x)
    leading = Decimal(10) ** frac
    return str(leading).replace(".", "")[:num_digits]

def get_last_digits(base, height, num_digits):
    """Calculates the last `num_digits` of base ^^ height using CRT."""
    m2 = 2 ** num_digits
    m5 = 5 ** num_digits

    def tower_mod(h, mod):
        if h == 0 or mod == 1:
            return 1
        # Calculate Euler's totient phi(mod) for powers of 2 or 5
        phi = mod // 2 if mod % 2 == 0 else (mod // 5) * 4
        e = tower_mod(h - 1, phi)
        return pow(base, e + phi, mod)

    r2 = 0 if base % 2 == 0 else tower_mod(height, m2)
    r5 = 0 if base % 5 == 0 else tower_mod(height, m5)

    # Combine mod 2^k and mod 5^k via Chinese Remainder Theorem
    ans = (r2 * m5 * pow(m5, -1, m2) + r5 * m2 * pow(m2, -1, m5)) % (10 ** num_digits)
    return str(ans).zfill(num_digits)

if __name__ == "__main__":
    digits = 50  # Change this to get more or fewer digits!

    for b in:
        print(f"=== {b} ^^ {b} ({digits} digits) ===")
        first = get_first_digits(b, b, digits)
        last = get_last_digits(b, b, digits)
        print(f"First {digits}: {first}...")
        print(f"Last  {digits}: ...{last}\n")
