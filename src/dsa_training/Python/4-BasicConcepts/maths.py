"""
Asyncio import statement as i am using async style of programming
"""


import math


class Maths:
    """Maths classs"""

    def count_digits_of_a_number(self, value: int) -> int:
        """Problem Count Digits of a Number. Count digits of a number"""
        if value == 0:
            return 1
        count = 0
        while value > 0:
            value //= 10
            count += 1
        return count

    def count_digits_of_a_number_opt(self, value: int) -> int:
        ''' log10 optimizations for count of numbers '''
        return int(math.log10(value) + 1)

    def count_odd_digits(self, value: int) -> int:
        ''' Program to Count number of Odd Numbers '''
        counter = 0
        while value:
            rem = value % 10
            value //= 10
            if rem % 2 != 0:
                counter += 1
        return counter

    def reverse_a_number(self, value: int) -> int:
        ''' Reverse a Number '''
        new_value = 0
        while value:
            new_value = (new_value * 10) + (value % 10)
            value //= 10
        return new_value

    def palindrome_number(self, value: int) -> bool:
        ''' Check whether the number is palindrome or not '''
        copy_value = value
        new_value = 0
        while value:
            new_value = (new_value * 10) + (value % 10)
            value //= 10
        return new_value == copy_value

    def return_largest_digit_in_a_number(self, value: int) -> int:
        ''' Return Largest Digit in a Number '''
        largest_digit = -1
        while value:
            digit = value % 10
            value //= 10
            if digit > largest_digit:
                largest_digit = digit
        return largest_digit

    def factorial_of_given_number(self, value) -> int:
        ''' Print factorial of given Number '''
        fact = 1
        while value:
            fact *= value
            value -= 1
        return fact

    def find_num_of_digits(self, n) -> int:
        ''' Private Function to find number of digits '''
        count_n = 0

        if n == 0:
            return 1

        while n:
            n //= 10
            count_n += 1

        return count_n

    def check_number_is_armstrong(self, value) -> bool:
        ''' Check Armstrong or Not '''
        if value < 0:
            return False
        power_value = self.find_num_of_digits(value)
        original_value = value
        sum_value = 0

        while value:
            digit = value % 10
            sum_value += digit ** power_value
            value //= 10
        return sum_value == original_value

    def check_for_perfect_number(self, value) -> bool:
        ''' Perfect Number : divisibles sum is equal to the value '''
        if value <= 1:
            return False
        else:
            copy_value = value
            divisibles = 0
            for i in range(1, math.ceil((copy_value//2)+1)):
                if value % i == 0:
                    divisibles += i
            return value == divisibles

    def check_prime_number(self, value):
        ''' A prime number is a number which has no divisors except 1 
        and itself. '''
        if value == 1:
            return False
        for i in range(2, int(value ** 0.5) + 1):
            if value % i == 0:
                return False
        return True

    def count_prime_numbers_till_n(self, value):
        ''' number of prime numbers in the range [1, n] '''
        count = 0
        for i in range(2, value + 1):
            is_prime = True
            for j in range(2, i):
                if i % j == 0:
                    is_prime = False
                    break
            if is_prime:
                count += 1
        return count

    def gcd_of_two_numbers(self, value1, value2):
        ''' Find GCD of 2 numbers '''
        value = min(value1, value2)
        gcd = 1
        for i in range(2, value + 1):
            if value1 % i == 0 and value2 % i == 0:
                gcd = i
        return gcd


maths = Maths()

result = maths.count_digits_of_a_number(908989)
print(result)

result = maths.count_digits_of_a_number_opt(908989)
print(result)

result = maths.count_odd_digits(73733)
print(result)

result = maths.reverse_a_number(54)
print(result)

result = maths.palindrome_number(545)
print(result)

result = maths.return_largest_digit_in_a_number(8954519)
print(result)

result = maths.factorial_of_given_number(5)
print(result)

result = maths.check_number_is_armstrong(54)
print(result)

result = maths.check_for_perfect_number(28)
print(result)

result = maths.check_prime_number(7)  # 28
print(result)
