# Introduction
The Fermat Primality Test is a probabilistic algorithm used to determine if a number is prime. It is based on Fermat's Little Theorem, which states that if `p` is a prime number, then for any integer `a` such that `1 < a < p`, it holds that `a^(p-1) ≡ 1 (mod p)`. This test is useful for quickly checking the primality of large numbers, especially in cryptographic applications.

# Usage

result = fermat_primality_test(13)
print(result)  # Output: True


# Detailed Explanation
The implementation consists of two main functions: `modular_exponentiation` and `fermat_primality_test`. The `modular_exponentiation` function computes `(base^exponent) % modulus` efficiently using the method of exponentiation by squaring. The `fermat_primality_test` function performs the primality test by selecting a random base `a` and checking if `a^(n-1) % n` equals 1 for `k` iterations. If any iteration fails, `n` is composite; otherwise, it is likely prime.

# Complexity Analysis
- **Time Complexity:** The time complexity of the `modular_exponentiation` function is O(log exponent), and the `fermat_primality_test` runs in O(k * log n) where `k` is the number of iterations.
- **Space Complexity:** The space complexity is O(1) as we are using a constant amount of space regardless of the input size.