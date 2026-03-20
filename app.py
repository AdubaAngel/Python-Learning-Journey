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

#course = 'Python \"Programming'  #\ is an escape character and \" is an escape sequence
course = "python programming"
print(course)

#Formatted String 
first = "Angel"
last = "Aduba"
full = f"{first} {last}"
print(full)
full_with_len = f"{len(first)} {last}" #Calling the len() function here to get the length of this string. When using formated strings, you can put any valid expressions in between curly braces
print(full_with_len)

#String Functions

#The len() function is not only limited to strings. It is general purpose. 
#Everything in python is an object and objects have functions we call methods that we can access using the dot (.) notation 
print(course.upper())#As the name suggests, transforms the string to upper
print(course.lower())#This method transforms the string to lower case
print(course.title()) #This method will capitalize the first letter of every word
print(course.strip())#Trim any white space at the beginning or end of yyour string. This is useful when we recieve input from the user. 
print(course.find("pro"))#Find the index of any input, however it is case sensitive, so you must be careful with that
print(course.replace("p", "j"))#Replacing the first input with the second, replace p with j
print("pro" in course)#Check for the existence of a character or a sequence of characters in your string. This expression returns a boolean while find() returns the index
print("swift" not in course)#Check if our string does not contain a charcter or sequence of characters

