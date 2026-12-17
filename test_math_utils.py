from math_utils import is_prime, fib, gcd


def test_is_prime():
    assert is_prime(2) == True
    assert is_prime(7) == True
    assert is_prime(9) == False
    assert is_prime(1) == False


def test_fib():
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(10) == 55


def test_gcd():
    assert gcd(48, 18) == 6
    assert gcd(17, 5) == 1