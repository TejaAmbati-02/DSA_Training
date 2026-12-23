from math import sqrt, factorial
import heapq

val = []
heapq.heappush(val, 10)
heapq.heappush(val, 7)
heapq.heappush(val, 9)
heapq.heappush(val, 12)
heapq.heappush(val, 1)
print(val)
heapq.heappop(val)
print(val)
heapq.heappushpop(val, 9)
print(val)
heapq.heapreplace(val, 29)
print(val)

heapq.heapreplace(val, 1)
print(val)

print(heapq.nlargest(3, [7, 1, 5, 3, 10]))

print(heapq.nsmallest(3, [7, 1, 5, 3, 10]))

arr = [7, 8, 2, 1, -16, 6]
val = []

for items in arr:
    heapq.heappush(val, items)
print(val)


arr = [7, 8, 2, 1, -16, 6]
heapq.heapify(arr)
print(arr)

arr = [6, 7, 8, 9, 10]
pq = []

for item in arr:
    heapq.heappush(pq, -1 * item)

print(-1 * pq[0])

import bisect

arr = [4, 5, 6, 7, 7, 9, 10, 12, 12, 13]
print(bisect.bisect_left(arr, 5))
print(bisect.bisect_right(arr, 5))
bisect.insort(arr, 5)
print(arr)


import itertools

arr = [1, 5, 6, 7]
print(list(itertools.combinations(arr, 2)))
print(list(itertools.combinations(arr, 3)))
print(list(itertools.combinations_with_replacement(arr, 3)))
print(list(itertools.permutations(arr, 2)))

arr1 = [1, 2]
arr2 = [3, 4]
arr3 = [5, 6]
print(list(itertools.product(arr1, arr2, arr3)))


# arr = [1,2]
# list(itertools.cycle(arr))


arr = list(itertools.repeat(5, 6))
print(arr)

print(list(itertools.chain([1, 2], [5, 6], [3, 4])))

arr = [1, 3, 6, 10]
print(list(itertools.accumulate(arr)))

print(list(itertools.accumulate(arr, lambda x, y: x * y)))

import math

print(math.pi)
print(math.e)
print(math.pow(2, 3))

print(math.sqrt(16))

print(math.factorial(16))

print(math.gcd(10, 15))

print(math.lcm(10, 15))

print(math.ceil(10.7))

print(math.floor(10.7))

print(math.isfinite(True))
print(math.isfinite(float("inf")))


print(math.isinf(True))
print(math.isinf(float("inf")))

import random

print(random.random())
print(random.randint(1, 10))
print(random.randrange(0, 100, 2))

print(random.choice([1, 6, 7, 8]))

print(random.sample([1, 6, 7, 8], 2))

arr = [1, 5, 6, 7]
random.shuffle(arr)
print(arr)

print(random.uniform(1.0, 10.0))
