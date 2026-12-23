# Pattern 1
# *****
# *****
# *****
# *****
# *****

n = 5
for i in range(1, n + 1):
    print("*" * n)

print("==============")

# Pattern 2
# *
# **
# ***
# ****
for i in range(1, n + 1):
    print("*" * i)

print("==============")

# Pattern 3
# 1
# 12
# 123
# 1234
# 12345

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()

print("==============")

# Pattern 4
# 1
# 22
# 333
# 4444
# 55555

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(i, end="")
    print()

print("==============")

# Pattern 5
for i in range(1, n + 1):
    for j in range(1, n - i + 2):
        print("*", end="")
    print()

print("==============")

# Pattern 6
for i in range(1, n + 1):
    for j in range(1, n - i + 2):
        print(j, end="")
    print()

print("==============")

# Pattern 7
for i in range(1, n + 1):
    for j in range(1, n - i + 1):
        print(" ", end="")
    for j in range(1, 2 * i):
        print("*", end="")
    print()

print("======Pattern 8========")

# Pattern 8
n = 5
for i in range(n + 1, 1, -1):
    for j in range((n + 1) - i):
        print(" ", end="")
    for k in range(2 * i - 3):
        print("*", end="")
    print()

print("==============")

# Pattern 9
for i in range(1, n):
    for j in range(1, n - i + 1):
        print(" ", end="")
    for j in range(1, 2 * i):
        print("*", end="")
    print()
for i in range(n + 1, 1, -1):
    for j in range((n + 1) - i):
        print(" ", end="")
    for k in range(2 * i - 3):
        print("*", end="")
    print()

print("==============")

# Pattern 10
for i in range(1, n):
    print("*" * i)
for i in range(1, n + 1):
    for j in range(1, n - i + 2):
        print("*", end="")
    print()

print("==============")


# Pattern 11
for i in range(1, n + 1):
    for j in range(1, i + 1):
        if (i + j) % 2 == 0:
            print("1", end="")
        else:
            print("0", end="")
    print()

print("==============")


# Pattern 12
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")

    for j in range(2 * (n - i)):
        print(" ", end="")

    for j in range(i, 0, -1):
        print(j, end="")

    print()

print("==============")

# Pattern 13
counter = 1
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(counter, end=" ")
        counter += 1
    print()

print("==============")

# Pattern 14
for i in range(1, n + 1):
    start_char = 65
    for j in range(1, i + 1):
        print(chr(start_char), end=" ")
        start_char += 1
    print()

print("==============")

# Pattern 15
for i in range(1, n + 1):
    start_char = 65
    for j in range(n - i + 1, 0, -1):
        print(chr(start_char), end=" ")
        start_char += 1
    print()

print("==============")

# Pattern 16
start_value = 65
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(chr(start_value), end="")
    print()
    start_value += 1

print("==============")

# Pattern 17
for i in range(n):
    print(" " * (n - i - 1), end="")

    for j in range(i + 1):
        print(chr(ord("A") + j), end="")

    for j in range(i - 1, -1, -1):
        print(chr(ord("A") + j), end="")

    print()

print("==============")

# Pattern 18
for i in range(n):
    starting_value = ord("A") + (n - i - 1)
    for ch in range(starting_value, ord("A") + n):
        print(chr(ch), end=" ")
    print()

print("==============")

# Pattern 19
for i in range(n):
    # Left stars
    for j in range(n - i):
        print("*", end="")

    # Middle spaces
    for j in range(2 * i):
        print(" ", end="")

    # Right stars
    for j in range(n - i):
        print("*", end="")

    print()

# Lower half
for i in range(n):
    # Left stars
    for j in range(i + 1):
        print("*", end="")

    # Middle spaces
    for j in range(2 * (n - i - 1)):
        print(" ", end="")

    # Right stars
    for j in range(i + 1):
        print("*", end="")

    print()

print("==============")

# Pattern 20
# Upper half
for i in range(1, n + 1):
    # Left stars
    for j in range(i):
        print("*", end="")

    # Middle spaces
    for j in range(2 * (n - i)):
        print(" ", end="")

    # Right stars
    for j in range(i):
        print("*", end="")

    print()

# Lower half
for i in range(n - 1, 0, -1):
    # Left stars
    for j in range(i):
        print("*", end="")

    # Middle spaces
    for j in range(2 * (n - i)):
        print(" ", end="")

    # Right stars
    for j in range(i):
        print("*", end="")

    print()

print("==============")

# Pattern 21

for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i == 1 or i == n or j == 1 or j == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()

print("==============")

# Pattern 22
for i in range(2 * n - 1):
    for j in range(2 * n - 1):
        top = i
        bottom = (2 * n - 2) - i
        left = j
        right = (2 * n - 2) - j
        value = n - min(min(top, bottom), min(left, right))

        print(value, end="")
        if j < 2 * n:
            print(" ", end="")

    # Move to the next row
    print()
