print ("Hello World!")
print ()                                                #This leaves a line 
print ("My name is Python")

# Python Keywords
import keyword
print(keyword.kwlist)
#['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 
# 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 
# 'return', 'try', 'while', 'with', 'yield']



# Basic assignment
name = "John"
age = 25
height = 5.9
is_student = True

# Multiple assignment
x, y, z = 1, 2, 3
a = b = c = 0

# Variable naming rules
my_var = "valid"       # Valid
_private = "valid"     # Valid
myVar = "valid"        # Valid
MY_CONSTANT = "valid"  # Valid

# 1variable = "invalid" # Invalid - starts with number
# my-var = "invalid"    # Invalid - contains hyphen
# my var = "invalid"    # Invalid - contains space


x = 10        # int
x = "Hello"   # now str
x = 3.14      # now float


# Data Types
# Integer
x = 10
y = -5
z = 0b1010  # binary (10 in decimal)
print (z)

# Float
pi = 3.14159
scientific = 1.5e3  # 1500.0

# Complex
complex_num = 3 + 4j

# String
name = "Alice"
greeting = "Hello"
multi_line = """This is
a multi-line
string"""

# String operations
first = "Hello"
last = "World"
full = first + " " + last  # concatenation
repeated = "Ha" * 3  # "HaHaHa"

#Boolean Type
is_valid = True
is_empty = False

# Sequence Types

# List (mutable)
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

# Tuple (immutable)
coordinates = (10, 20)
person = ("John", 25, "New York")
single_item = (42,)  # Note the comma

# Range
numbers = range(5)      # 0, 1, 2, 3, 4
even = range(0, 10, 2)  # 0, 2, 4, 6, 8

#Mapping Type # Dictionary
person = {
    "name": "Alice",
    "age": 30,
    "city": "London"
}
empty_dict = {}

#Set Types
# Set (mutable)
fruits = {"apple", "banana", "cherry" }
numbers = {1, 2, 3, 4, 5}
print (type(fruits))

# Frozenset (immutable)
immutable_set = frozenset([1, 2, 3])
print(type(immutable_set))

# Binary Types
# Bytes
data = b"Hello"
print (data)
bytes_arr = bytes([65, 66, 67])  # ABC
print (bytes_arr)


# Bytearray (mutable bytes)
mutable_data = bytearray(b"Hello")

# Memoryview
mv = memoryview(b"Hello")
print (mv)


print()
'''Output with print()'''
# Basic output
print("Hello, World!")

# Multiple items
print("Name:", "John", "Age:", 25)

# Format specifiers
name = "Alice"
age = 30
print(f"My name is {name} and I'm {age}")  # f-string
print("My name is {} and I'm {}".format(name, age))  # format()
print("My name is %s and I'm %d" % (name, age))  # % formatting

# Print with custom separator and end
print("a", "b", "c", sep="-")  # a-b-c
print("Hello", end=" ")
print("World")  # Hello World

'''
# Print to file
with open("output.txt", "w") as f:
    print("Writing to file", file=f)
'''

# Basic input
#name = input("Enter your name: ")

# Input always returns string
#age = input("Enter your age: ")  # Returns string, not integer

# To integer
int("123")      # 123
int(3.14)       # 3
int("1010", 2)  # 10 (binary to decimal)

# To float
float("3.14")   # 3.14
float(42)       # 42.0

# To string
str(123)        # "123"
str(True)       # "True"
str([1,2,3])    # "[1, 2, 3]"

# To boolean
bool(1)         # True
bool(0)         # False
bool("")        # False
bool("text")    # True

# To list
list("hello")       # ['h', 'e', 'l', 'l', 'o']
list((1, 2, 3))     # [1, 2, 3]

# To tuple
tuple([1, 2, 3])    # (1, 2, 3)

# To set
set([1, 2, 2, 3])   # {1, 2, 3}

# Python automatically converts in some operations
result = 3 + 4.5  # int + float = float (7.5)
print(result, type(result))

a = 10
b = 3


# Arithmetic Operators
addition = a + b        # 13
subtraction = a - b     # 7
multiplication = a * b  # 30
division = a / b        # 3.333...
floor_division = a // b # 3
modulus = a % b         # 1
exponent = a ** b       # 1000

# Unary operators
x = 5
negative = -x  # -5

# Comparison Operators
x = 10
y = 5

equal = x == y          # False
not_equal = x != y      # True
greater_than = x > y    # True
less_than = x < y       # False
greater_equal = x >= y  # True
less_equal = x <= y     # False

# Chained comparisons
result = 1 < x < 20     # True

#Logical Operators
a = True
b = False

and_result = a and b    # False
or_result = a or b      # True
not_result = not a      # False

# Short-circuit evaluation
result = False and print("This won't print")  # False
result = True or print("This won't print")    # True

#Assignment Operators
x = 5
x += 3   # x = x + 3 (8)
x -= 2   # x = x - 2 (6)
x *= 4   # x = x * 4 (24)
x /= 3   # x = x / 3 (8.0)
x //= 2  # x = x // 2 (4.0)
x %= 3   # x = x % 3 (1.0)
x **= 2  # x = x ** 2 (1.0)

# Bitwise assignment
x = 10
x &= 7   # x = x & 7
x |= 3   # x = x | 3
x ^= 5   # x = x ^ 5
x >>= 2  # x = x >> 2
x <<= 1  # x = x << 1

#Bitwise Operators
a = 60  # 0011 1100 in binary
b = 13  # 0000 1101 in binary

# AND
result = a & b  # 12 (0000 1100)

# OR
result = a | b  # 61 (0011 1101)

# XOR
result = a ^ b  # 49 (0011 0001)

# NOT (complement)
result = ~a     # -61 (1100 0011)

# Left shift
result = a << 2 # 240 (1111 0000)

# Right shift
result = a >> 2 # 15 (0000 1111)

# Membership Operators
# Lists
fruits = ["apple", "banana", "cherry"]
print("apple" in fruits)     # True
print("grape" not in fruits) # True

# Strings
text = "Hello World"
print("World" in text)       # True
print("Python" not in text)  # True

# Dictionaries (checks keys)
person = {"name": "John", "age": 30}
print("name" in person)      # True
print("John" in person)      # False (checks keys, not values)

#Identity Operators
# is - checks if same object in memory
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a is c)       # True (same object)
print(a is b)       # False (different objects)
print(a is not b)   # True

# With immutable types, Python may reuse objects
x = 5
y = 5
print(x is y)       # True (small integers are cached)

x = 500
y = 500
print(x is y)       # Might be True or False depuding on Python implementation

# Built-in functions
print(len("Hello"))          # 5
print(type(42))              # <class 'int'>
print(abs(-5))               # 5
print(round(3.14159, 2))     # 3.14
print(max(1, 5, 3))          # 5
print(min(1, 5, 3))          # 1
print(sum([1, 2, 3]))        # 6
print(sorted([3, 1, 2]))     # [1, 2, 3]
print(list(enumerate(['a', 'b', 'c'])))  # [(0, 'a'), (1, 'b'), (2, 'c')]
print(list(zip(['a', 'b'], [1, 2])))     # [('a', 1), ('b', 2)]

x = 42
print(type(x))           # <class 'int'>
print(isinstance(x, int)) # True
print(isinstance(x, (int, float)))  # True

