def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def two_digit_primes(num):
    if num < 10:
        for i in range(10, 100):
            if is_prime(i):
                print(i)
    return

two_digit_primes(50)