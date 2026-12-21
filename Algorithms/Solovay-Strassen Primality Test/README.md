# Solovay-Strassen Primality Test

## Introduction
The Solovay-Strassen algorithm is a probabilistic method for determining whether a number is prime. It is particularly useful for large integers where deterministic tests become computationally expensive. This algorithm can provide a high level of confidence in the primality of a number with a specified number of iterations.

## Usage

result = solovay_strassen(n, k)

Where `n` is the number to test for primality and `k` is the number of iterations for the test. A return value of `True` indicates that `n` is probably prime, while `False` indicates that it is composite.

## Detailed Explanation
The algorithm works by using the Jacobi symbol and modular exponentiation. For each iteration, it randomly selects a base `a` and computes the Jacobi symbol of `a` with respect to `n`. It then checks if the modular exponentiation of `a` raised to `(n-1)/2` modulo `n` matches the Jacobi symbol. If any of these checks fail, `n` is composite. If all checks pass for `k` iterations, `n` is probably prime.

## Complexity Analysis
- **Time Complexity:** The time complexity is O(k * log(n)^2) due to the k iterations and the logarithmic time complexity of modular exponentiation and Jacobi symbol calculations.
- **Space Complexity:** The space complexity is O(1) as the algorithm uses a constant amount of space regardless of the input size.