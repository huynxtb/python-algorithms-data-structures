# Introduction
The Miller-Rabin Primality Test is a probabilistic algorithm used to determine if a number is prime. It is particularly useful for large numbers where traditional methods become inefficient. The deterministic variant of this test can be used with a specific set of bases to guarantee correctness for numbers within certain ranges.

# Usage

result = is_prime(29)  # Returns True, since 29 is prime
result = is_prime(15)  # Returns False, since 15 is not prime


# Detailed Explanation
The function `is_prime` first checks for trivial cases (numbers less than or equal to 1, and small primes). It then expresses `n-1` as `d * 2^r` for some integer `r`. The `miller_test` function checks if a randomly chosen base `a` satisfies the conditions of the Miller-Rabin test. If any base fails the test, `n` is composite. The process is repeated `k` times to reduce the probability of error.

# Complexity Analysis
The time complexity of the Miller-Rabin test is O(k * log(n)^3), where `k` is the number of iterations and `n` is the number being tested. The space complexity is O(1) since the algorithm uses a constant amount of space.