def length_of_string(name):
    count = 0
    for element in name:
        count += 1
    return count


name = "Teja"

print(len(name))

print(length_of_string(name))

arr = [1, 5, 6, 7, 4]

print(sorted(arr))
print(arr)


print(sorted(arr, reverse=True))
print(arr)


print(arr)
arr.sort()
print(arr)


arr.sort(reverse=True)
print(arr)


arr = [-1, 5, -6, 7, 4]

print(sorted(arr, key=lambda x: abs(x)))

fruits_list = ["apple", "pineapple", "kiwi"]

print(sorted(fruits_list, key=len, reverse=True))

arr = [-15, 6, 8, 7]
print(min(arr))
print(max(arr))
print(max(arr, key=lambda x: abs(x)))

fruits_list = ["apple", "pineapple", "kiwi"]

print(max(fruits_list, key=len))

print(sum(arr))

print(sum(arr, start=10))

from math import prod

print(prod(arr))
print(len(arr))


arr = [True, False, True]
print(any(arr))
print(all(arr))

arr = [1, 6, 1, 7]
print(arr.count(1))


def count_element_in_list(arr, num):
    count = 0
    for el in arr:
        if el == num:
            count = count + 1
    return count


print(count_element_in_list(arr, 1))


arr = [5, 6, 1, 3]
print(list(enumerate(arr)))

for index, value in enumerate(arr):
    print(index, value)

for i in range(0, len(arr)):
    print(i, arr[i])

arr = [5, 6, 1]
print(arr)
print(list(reversed(arr)))
print(list(range(5)))
print(list(range(2, 5)))
print(list(range(2, 15, 3)))

from collections import deque, Counter, defaultdict, OrderedDict, namedtuple

dq = deque([2, 3, 1])
dq.append(5)
print(dq)
dq.appendleft(7)
print(dq)
dq.pop()
print(dq)
dq.popleft()
print(dq)

dq.extend([10, 90])
print(dq)

dq.extendleft([89, "Teja"])
print(dq)

dq.rotate(2)
print(dq)

print(len(dq))


print("=======Counter========")
arr = Counter([1, 2, 2, 3, 2, 3, 3, 4])
print(arr[1])
print(arr[4])
print(arr[3])
print(arr[10])
print(arr.most_common(1))  # 1st most common element, insertion order
print(arr.most_common(2))  # 1st and 2nd most common element, insertion order
print(list(arr.elements()))  # gives Iterator
arr.update([7, 3])
print(list(arr.elements()))
arr.subtract([7, 3])
print(list(arr.elements()))

c1 = Counter([1, 2, 2, 3, 2, 3, 3, 4])
c2 = Counter([3, 3, 1, 4, 5])
c3 = c1 - c2
print(list(c3.elements()))

c3 = c2 - c1
print(list(c3.elements()))

c3 = c1 + c2
print(list(c3.elements()))

c3 = c1 & c2
print(list(c3.elements()))

c3 = c1 | c2
print(list(c3.elements()))


print("=======Default Dict========")
dd = defaultdict(int)

dd[1] = "teja"
dd["Ambati"] = "teja"
dd["u"] = 99
dd["list"] = [1, 2, 3, 4]
print(dd["list"])
print(dd["zyc"])
