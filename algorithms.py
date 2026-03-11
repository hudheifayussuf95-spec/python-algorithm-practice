# Reverse a string
def reverse_string(text):
    return text[::-1]


# Check if number is even
def is_even(number):
    return number % 2 == 0


# Check if number is prime
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


# Find largest number in a list
def find_max(numbers):
    return max(numbers)