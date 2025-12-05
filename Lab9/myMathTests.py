#Thomas Reece      10-03-2025
#Lab week 9 - this program uses units tests to determine if there are bugs in the functions of myMath.py

import myMath

def test_add():
    assert myMath.add(1, 2) == 3
    assert myMath.add(-1, -1) == -2
    assert myMath.add(0, 0) == 0

def test_subtract():
    assert myMath.subtract(2,1) == 1
    assert myMath.subtract(2,2) == 0
    assert myMath.subtract(0,0) == 0

def test_multiply():
    assert myMath.multiply(2,2) == 4
    assert myMath.multiply(6,2) == 12
    assert myMath.multiply(5,5) == 25

def test_divide():
    assert myMath.divide(12,2) == 6
    assert myMath.divide(6,2) == 3 
    assert myMath.divide(4,2) == 2

def test_power():
    assert myMath.power(2,2) == 4
    assert myMath.power(3,3) == 27
    assert myMath.power(4,2) == 16

def test_factorial():
    assert myMath.factorial(1) == 1
    assert myMath.factorial(2) == 2
    assert myMath.factorial(3) == 6

def test_is_prime():
    assert myMath.is_prime(13) == True
    assert myMath.is_prime(12) == False
    assert myMath.is_prime(10) == False

def test_sum_of_digits():
    assert myMath.sum_of_digits(111) == 3
    assert myMath.sum_of_digits(000) == 0
    assert myMath.sum_of_digits(120) == 3

def test_gcd():
    assert myMath.gcd(12,18) == 6
    assert myMath.gcd(6,4) == 2
    assert myMath.gcd(7,21) == 7

def test_fib():
    assert myMath.fib(1) == 1
    assert myMath.fib(2) == 1
    assert myMath.fib(3) == 2

def test_lcm():
    assert myMath.lcm(6,8) == 24
    assert myMath.lcm(8,12) == 24
    assert myMath.lcm(4,9) == 36

def test_square_root():
    assert myMath.square_root(4) == 2
    assert myMath.square_root(9) == 3
    assert myMath.square_root(16) == 4

def test_abs_diff():
    assert myMath.abs_diff(1,2) == 1
    assert myMath.abs_diff(10,2) == 8
    assert myMath.abs_diff(13,4) == 9

def test_log():
    assert myMath.log(1) == 0
    assert myMath.log(100) == 2
    assert myMath.log(10) == 1

def test_mod():
    assert myMath.mod(12,1) == 0
    assert myMath.mod(13,6) == 1
    assert myMath.mod(82,8) == 2

def test_mean():
    assert myMath.mean([1,2,3]) == 2
    assert myMath.mean([0,0,0]) == 0
    assert myMath.mean([4,5,6]) == 5

def test_median():
    assert myMath.median([1,2,3]) == 2
    assert myMath.median([12,120,300]) == 120
    assert myMath.median([0,0,0]) == 0

def test_mode():
    assert myMath.mode([1,2,3,4,3]) == 3
    assert myMath.mode([1,1,1,1]) == 1
    assert myMath.mode([1,2,3,4,5,2]) == 2

def test_celsius_to_fahrenheit():
    assert myMath.celsius_to_fahrenheit(0) == 32
    assert myMath.celsius_to_fahrenheit(5) == 41
    assert myMath.celsius_to_fahrenheit(10) == 50

def test_fahrenheit_to_celsius():
    assert myMath.fahrenheit_to_celsius(32) == 0
    assert myMath.fahrenheit_to_celsius(41) == 5
    assert myMath.fahrenheit_to_celsius(50) == 10

def test_inverse():
    assert myMath.inverse(1) == 1
    assert myMath.inverse(2) == 0.5
    assert myMath.inverse(4) == 0.25

def test_triangular_number():
    assert myMath.triangular_number(10) == 55
    assert myMath.triangular_number(5) == 15
    assert myMath.triangular_number(7) == 28

