"""
Math & Number Theory
Module 21 — Math & Number Theory
"""

from typing import List
import math


# ─── Sieve of Eratosthenes ───────────────────────────────────────────────────

def sieve(n: int) -> List[int]:
    """
    Sieve of Eratosthenes: generate all primes up to n.

    Time:  O(n log log n)
    Space: O(n)

    >>> sieve(30)
    [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    """
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n + 1, i):
                is_prime[j] = False
    return [i for i in range(2, n + 1) if is_prime[i]]


def count_primes(n: int) -> int:
    """
    LeetCode 204 — Count Primes.
    Count primes strictly less than n.

    Time:  O(n log log n)
    Space: O(n)

    >>> count_primes(10)
    4
    """
    if n < 2:
        return 0
    is_prime = [True] * n
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n, i):
                is_prime[j] = False
    return sum(is_prime)


# ─── Binary Exponentiation ────────────────────────────────────────────────────

def power(base: int, exp: int, mod: int = None) -> int:
    """
    Binary (fast) exponentiation: compute base^exp [mod p].

    Time:  O(log exp)
    Space: O(1)

    >>> power(2, 10)
    1024
    >>> power(2, 10, 1000)
    24
    """
    result = 1
    base = base % mod if mod else base
    while exp > 0:
        if exp & 1:
            result = result * base % mod if mod else result * base
        base = base * base % mod if mod else base * base
        exp >>= 1
    return result


def my_pow(x: float, n: int) -> float:
    """
    LeetCode 50 — Pow(x, n).
    Handle negative exponents.

    Time:  O(log n)
    Space: O(1)

    >>> abs(my_pow(2.0, 10) - 1024.0) < 1e-9
    True
    >>> abs(my_pow(2.0, -2) - 0.25) < 1e-9
    True
    """
    if n < 0:
        x = 1 / x
        n = -n
    result = 1.0
    while n > 0:
        if n & 1:
            result *= x
        x *= x
        n >>= 1
    return result


# ─── GCD / LCM ───────────────────────────────────────────────────────────────

def gcd(a: int, b: int) -> int:
    """
    Euclidean algorithm for GCD.

    Time:  O(log min(a, b))
    Space: O(1)

    >>> gcd(48, 18)
    6
    """
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """
    Least Common Multiple.

    Time:  O(log min(a, b))
    Space: O(1)

    >>> lcm(12, 18)
    36
    """
    return a * b // gcd(a, b)


# ─── Modular Arithmetic ───────────────────────────────────────────────────────

def mod_inverse(a: int, p: int) -> int:
    """
    Modular inverse of a mod p using Fermat's little theorem.
    Requires p to be prime.
    a^(-1) ≡ a^(p-2) (mod p)

    Time:  O(log p)
    Space: O(1)

    >>> mod_inverse(3, 7)
    5
    """
    return power(a, p - 2, p)


def precompute_factorials(n: int, MOD: int):
    """
    Precompute factorials and inverse factorials for nCr mod p.

    Time:  O(n)
    Space: O(n)

    Returns (fact, inv_fact)
    """
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i-1] * i % MOD
    inv_fact = [1] * (n + 1)
    inv_fact[n] = mod_inverse(fact[n], MOD)
    for i in range(n - 1, -1, -1):
        inv_fact[i] = inv_fact[i+1] * (i+1) % MOD
    return fact, inv_fact


def ncr_mod_p(n: int, r: int, fact: List[int], inv_fact: List[int], MOD: int) -> int:
    """
    Compute C(n, r) mod p using precomputed factorials.

    Time:  O(1)
    Space: O(1)

    >>> MOD = 10**9+7
    >>> fact, inv_fact = precompute_factorials(100, MOD)
    >>> ncr_mod_p(10, 3, fact, inv_fact, MOD)
    120
    """
    if r < 0 or r > n:
        return 0
    return fact[n] * inv_fact[r] % MOD * inv_fact[n-r] % MOD


# ─── Euler's Totient Function ────────────────────────────────────────────────

def euler_totient(n: int) -> int:
    """
    Euler's Totient Function φ(n) = count of integers in [1,n] coprime to n.

    Time:  O(sqrt(n))
    Space: O(1)

    >>> euler_totient(12)
    4
    """
    result = n
    p = 2
    temp = n
    while p * p <= temp:
        if temp % p == 0:
            while temp % p == 0:
                temp //= p
            result -= result // p
        p += 1
    if temp > 1:
        result -= result // temp
    return result


# ─── Prime Factorization ─────────────────────────────────────────────────────

def prime_factors(n: int) -> dict:
    """
    Prime factorization of n.

    Time:  O(sqrt(n))
    Space: O(log n)

    >>> prime_factors(360)
    {2: 3, 3: 2, 5: 1}
    """
    factors = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    MOD = 10**9 + 7
    fact, inv_fact = precompute_factorials(1000, MOD)
    assert ncr_mod_p(10, 3, fact, inv_fact, MOD) == 120
    assert euler_totient(12) == 4
    assert prime_factors(360) == {2: 3, 3: 2, 5: 1}
    print("All math_number_theory checks passed.")
