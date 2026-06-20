def hello_world():
    print("Hello, World!")


hello_world()


def add_primes(a, b):
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    if not is_prime(a) or not is_prime(b):
        raise ValueError(f"{a} and {b} must both be prime numbers")
    return a + b


print(add_primes(3, 5))
