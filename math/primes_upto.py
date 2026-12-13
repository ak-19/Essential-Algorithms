def sieve_eratosthenes(n: int) -> list[int]:
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(n**0.5) + 1):
        if is_prime[p]:
            for multiple in range(p*p, n+1, p):
                is_prime[multiple] = False
    return [i for i, prime in enumerate(is_prime) if prime]

# memory efficient and faster using bytearray instad of bolean or int
def get_primes(limit):
    isprime = bytearray(b"\x01") * (limit + 1)
    isprime[0] = 0
    if limit >= 1: isprime[1] = 0
    for prime in range(2, isqrt(limit) + 1):
        if isprime[prime]:
            start = prime * prime
            isprime[start::prime] = bytes((limit - start) // prime + 1)
    return isprime


print(sieve_eratosthenes(30))  # Example usage