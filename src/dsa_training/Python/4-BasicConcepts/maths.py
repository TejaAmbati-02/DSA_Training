"""
Asyncio import statement as i am using async style of programming
"""

import asyncio
import math


class Maths:
    """Maths classs"""

    def count_digits_of_a_number(self, value):
        """Problem Count Digits of a Number. Count digits of a number"""
        if value == 0:
            return 1
        count = 0
        while value > 0:
            value //= 10
            count += 1
        return count

    def count_digits_of_a_number_opt(self, value):
        ''' log10 optimizations for count of numbers '''
        return int(math.log10(value) + 1)
    
    def count_odd_digits(self, value):
        ''' Program to Count number of Odd Numbers '''
        counter = 0
        while (value):
            rem = value % 10
            value //= 10
            
            if rem % 2 != 0:
                counter += 1
        return counter


maths = Maths()

result = maths.count_digits_of_a_number(908989)
print(result)

result = maths.count_digits_of_a_number_opt(908989)
print(result)

result = maths.count_odd_digits(73733)
print(result)
