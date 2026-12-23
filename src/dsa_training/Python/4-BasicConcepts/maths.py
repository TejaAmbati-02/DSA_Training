'''
Asyncio import statement as i am using async style of programming
'''

import asyncio


# Count digits of a number
class Maths:
    ''' Maths classs'''

    async def count_digits_of_a_number(self, value):
        '''Problem Count Digits of a Number'''
        if value < 10:
            return 1
        elif value <= 99:
            return 2
        elif value <= 999:
            return 3
        count = 0
        while value > 0:
            value //= 10
            count += 1
        return count


maths = Maths()
result = asyncio.run(maths.count_digits_of_a_number(908989))
print(result)
