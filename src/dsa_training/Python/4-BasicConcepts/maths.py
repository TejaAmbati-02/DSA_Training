"""
Asyncio import statement as i am using async style of programming
"""


import math


class Maths:
    """Maths classs"""

    def count_digits_of_a_number(self, value: int):
        """Problem Count Digits of a Number. Count digits of a number"""
        if value == 0:
            return 1
        count = 0
        while value > 0:
            value //= 10
            count += 1
        return count

    def count_digits_of_a_number_opt(self, value: int):
        ''' log10 optimizations for count of numbers '''
        return int(math.log10(value) + 1)

    def count_odd_digits(self, value: int):
        ''' Program to Count number of Odd Numbers '''
        counter = 0
        while value:
            rem = value % 10
            value //= 10
            if rem % 2 != 0:
                counter += 1
        return counter

    def reverse_a_number(self, value: int):
        ''' Reverse a Number '''
        new_value = 0
        while value:
            new_value = (new_value * 10) + (value % 10)
            value //= 10
        return new_value

    def palindrome_number(self, value: int):
        ''' Check whether the number is palindrome or not '''
        copy_value = value
        new_value = 0
        while value:
            new_value = (new_value * 10) + (value % 10)
            value //= 10
        return new_value == copy_value

    def return_largest_digit_in_a_number(self, value: int):
        ''' Return Largest Digit in a Number '''
        largest_digit = -1
        while value:
            digit = value % 10
            value //= 10
            if digit > largest_digit:
                largest_digit = digit
        return largest_digit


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
