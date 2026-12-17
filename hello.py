name = input("What is your name? ")
print("Welcome, " + name + ". Let's do some math.")


for i in range (1,6):
    print(i, "squared is", i * i) 

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


primes = [n for n in range(1, 21) if is_prime(n)]
print("Primes from 1 to 20:", primes)


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

print("First 10 Fibonacci numbers:", [fib(i) for i in range(10)])



def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

print("gcd(48, 18) =", gcd(48, 18))

