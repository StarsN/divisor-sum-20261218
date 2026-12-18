"""Sum of positive divisors (sigma) for up to 128 integers below 2^62.

Trial division by the primes below 1000, a deterministic Miller-Rabin
test for 64-bit integers, and Pollard's rho with Brent's cycle search
(restarting with a new constant when a cycle closes without a factor).
Reads /input/<id>.in and writes /output/<id>.out, honouring the
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR overrides used by grade-local.
"""

import os
import sys
from math import gcd


def _primes_below(limit):
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit:i] = b"\x00" * len(range(i * i, limit, i))
    return [i for i in range(limit) if sieve[i]]


SMALL_PRIMES = _primes_below(1000)

# Bases that decide primality for every integer below 2^64.
_MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _MR_BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n):
    """Return a nontrivial factor of the composite n."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = y
        while g == 1 and r <= 1 << 21:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if 1 < g < n:
            return g
        c += 1  # cycle closed without a factor: try another constant


def _factor_into(n, factors):
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            factors[m] = factors.get(m, 0) + 1
        else:
            d = pollard_rho(m)
            stack.append(d)
            stack.append(m // d)


def sigma(x):
    factors = {}
    n = x
    for p in SMALL_PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            factors[p] = e
            if n == 1:
                break
    if n > 1:
        _factor_into(n, factors)
    result = 1
    for p, e in factors.items():
        result *= (pow(p, e + 1) - 1) // (p - 1)
    return result


def solve(data):
    numbers = data.split()
    if not numbers:
        return ""
    count = int(numbers[0])
    cache = {}
    lines = []
    for token in numbers[1:1 + count]:
        x = int(token)
        value = cache.get(x)
        if value is None:
            value = sigma(x)
            cache[x] = value
        lines.append(str(value))
    return "\n".join(lines) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(in_dir):
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    if not names:
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    name = sorted(names)[0]
    with open(os.path.join(in_dir, name), "rb") as handle:
        answer = solve(handle.read())
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as handle:
        handle.write(answer)


if __name__ == "__main__":
    main()
