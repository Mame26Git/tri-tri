import math

def iterated_factorial_info(n):
    # Inner value k = n!
    k = math.factorial(n)
    
    # Stirling's approximation for log10(k!):
    # log10(k!) ≈ (k * ln(k) - k + 0.5 * ln(2 * pi * k)) / ln(10)
    ln_k = math.lgamma(n + 1) # ln(n!)
    
    log10_val = (k * ln_k - k + 0.5 * (math.log(2 * math.pi) + ln_k)) / math.log(10)
    
    total_digits = int(log10_val) + 1
    leading_digits = int(10**(log10_val - int(log10_val)) * 10**14)
    
    print(f"({n}!)! starts with: {leading_digits}...")
    print(f"Total digits:      {total_digits:,}")

iterated_factorial_info(150)
