print("Hello, World!")
print("My name is Python")
print("I am learning programming")
print(2 + 3)
print("2 + 3 = ", 2 + 3)

x = 5
y = 10

if x < y:
    print("x is smaller than y")

x = 5
y = 10

if x < y:
    print("x is smaller than y")

name = "Teja"
age = 26
city = "Machilipatnam"
print("My name is", name)
print(name, "is", age, "years old")
print(name, "lives in", city)

name = "Raj"
# Concatenation
print("Hello " + name)

# Repetition
print("Hello " * 3)

# Length
print(len(name))  # 3

print("Line 1\nLine 2")
print("Name:\tTeja")
print('He said "Hello"')

name = "Teja"
age = 26
print(f"My name is {name} and I am {age} years old")

text = "  Hello World  "
print(text.upper())
print(text.lower())
print(text.strip())
print(text.replace("World", "Python"))
print(text.find("World"))
# "  Hello World  "
#  0123456789

print(10 + 5)  # 15 (Add)
print(10 - 5)  # 5 (Subtract)
print(10 * 5)  # 50 (Multiply)
print(10 / 3)  # 3.333 (Division)
print(10 // 3)  # 3 (Floor Division)
print(10 % 3)  # 1 (Modulus/Remainder)
print(2**3)  # 8 (Power)

age = "25"
age_num = int(age)  # Converts string to int

price = 99.99
price_str = str(price)  # Converts float to string

print(5 == 5)  # True
print(5 != 3)  # True
print(5 > 3)  # True

marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
else:
    print("Grade C")

age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)  # Adult

age = 20
has_id = True
if age >= 18 and has_id:
    print("Can enter")

age = 25
if 18 <= age <= 65:
    print("Working age")

# Print numbers 0 to 4
for i in range(5):
    print(i)

# Print items in list
for fruit in ["apple", "banana"]:
    print(fruit)

for i in range(3):
    print(i)
else:
    print("Loop done!")


i = 1
while i <= 5:
    print(i)
    i = i + 1  # Important: Update i!

# while True:
#     print("This will run forever")
#     # Press Ctrl+C to stop


def greet(name):
    print(f"Hello, {name}!")


greet("Teja")  # Output: Hello, Tejs!
greet("Sai")  # Output: Hello, Sai!


def my_func(c1, c2, c3):
    print(c3 + " is smartest")


my_func(c1="Emil", c2="Tobias", c3="Linus")


def my_func1(country="India"):
    print("I am from " + country)


my_func1("Sweden")
my_func1()  # Uses default "India"


def my_func2(*kids):
    print("The youngest child is " + kids[2])


my_func("Emil", "Tobias", "Linus")


# Print your name and age.
def my_func3(details):
    print(f"Name is {details['name']} and age is {details['age']}")


details = {"name": "Teja", "age": 26}
my_func3(details)


# Create a calculator (+, -, *, /).
a = 5
b = 10
print(a + b)
print(a - b)
print(a * b)
print(a / b)


# Check if a number is even or odd.
num = 10
if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# Print numbers from 1 to 10 using a loop.
for i in range(1, 11):
    print(i)


# Write a function to greet someone.
def greet1(name):
    print(f"Hello, {name}!")


greet("Teja")
