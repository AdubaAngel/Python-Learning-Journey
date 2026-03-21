import math
# Fundamentals

# Variables
# These are used to store data in a computer memory

students_count = 1000  # Variable refeneces memory location
print(students_count)

# You can store several types of data. Primitive types being numbers, booleans and strings

rating = 4.99  # Floating point number
is_published = True  # Boolean values
course_name = "Python Programming"  # String value

message = """"
Hi, this is Angel, using triple quotes in python
"""

# Getting the length of strings using the built in function
# We get 18 because there are 18 characters in this variable
print(len(course_name))
# Getting a specific character in a string variable_name[index]
print(course_name[0])
# Returns the first character from the end of the string. This is a negative index
print(course_name[-1])
# Extract the first 3 characters of the string. variable_name[startIndex : endIndex], the character at the end index is not included
print(course_name[0: 3])
# Without an end index, it will start from the beginning and continue until the end of the string.
print(course_name[0:])
# Without a start index, by default, python will put zero there and we will get the first 3 letters of that string
print(course_name[: 3])
# Without the start or end index, this will return the full string
print(course_name[:])

# Escape Sequences

# course = 'Python \"Programming'  #\ is an escape character and \" is an escape sequence
course = "python programming"
print(course)

# Formatted String
first = "Angel"
last = "Aduba"
full = f"{first} {last}"
print(full)
# Calling the len() function here to get the length of this string. When using formated strings, you can put any valid expressions in between curly braces
full_with_len = f"{len(first)} {last}"
print(full_with_len)

# String Functions

# The len() function is not only limited to strings. It is general purpose.
# Everything in python is an object and objects have functions we call methods that we can access using the dot (.) notation
print(course.upper())  # As the name suggests, transforms the string to upper
print(course.lower())  # This method transforms the string to lower case
# This method will capitalize the first letter of every word
print(course.title())
# Trim any white space at the beginning or end of yyour string. This is useful when we recieve input from the user.
print(course.strip())
# Find the index of any input, however it is case sensitive, so you must be careful with that
print(course.find("pro"))
# Replacing the first input with the second, replace p with j
print(course.replace("p", "j"))
print("pro" in course)  # Check for the existence of a character or a sequence of characters in your string. This expression returns a boolean while find() returns the index
# Check if our string does not contain a charcter or sequence of characters
print("swift" not in course)


# NUMBERS IN PYTHON
# We have 3 types of numbers in python
x = 1  # Integer
y = 1.1  # Float
# Complex numbers are for example a + bi where i is the imaginary number
z = 1 + 2j  # j is now the imaginary number

# NUMBER FUNCTIONS
print(round(2.9))
print(abs(-2.9))  # Returns the absolute number
print(math.ceil(2.2))  # Getting the cieling of a number

# Other useful functions
# Gets inout from the user. The string is the label. Function returns a string so it is stored in x
x = input("x: ")
print(type(x))

# We want to print 1 + 1, but the issue is that x is stored as a string and we cannot concatenate 2 values of different types. We need to convert string 1 into a number and python has some methods for that.
y = int(x) + 1
print(f"x: {x}, y: {y}")
# int(x) #Number to ineger


# Conditional statements
temperature = 15
if temperature > 30:
    print("It's warm")
    print("Drink water")
elif temperature > 20:
    print("It's nice")
else:
    print("It's cold")
print("Done")
#Indentations matter, after the colon, you indent the phrase to ensure the statement will be printed, if you want it to end, remove the indentation on the last line. If you want multiple conditions, you use "elif", you use the same indentation pattern with the elif statement. You can also use the else block, if none of the previous statements are true, you use the else block and everything will be executed in that block. 
