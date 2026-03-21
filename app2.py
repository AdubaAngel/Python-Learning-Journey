import math

# Tenary Operator
# Check to see if the person applying is eligible or not
"""
age = 22
message = "Eligible" if age >= 18 else "Not eligible"
print(message)
"""

# This is a ternary operator. A cleaner way to write the if statement that checks validity

""" high_income = True
good_credit = True
student = True

if (high_income or good_credit) and not student: #The not operator inverses the value of a boolean. 
    print("Eligible")
else:
    print("Not Eligible") """

# With an and operator, both conditions have to be true, otherwise with the OR operator just one of the conditions have to be true

# Short circuit evaluation: Python starts from the first argument and it continues the evaluation until the end of the expression. However as soon as one of these arguments is false, it stops. This works with the and operator and the or operator. Logical operators are short circuit.

""" age = 22
if 18 <= age < 65:
    print("Eligible")

# How do we write this rule in math?
# This means age should be between 18 and 65. This is called chaining comparison operators.
18 <= age < 65 """

# When we want to repeat a task a certain number of times, we use loops to create repetitions

""" for number in range(1, 10, 2):
    print("Send Message", number, number * ".")
    
     #Starts from 1 and increases by 2 but never reaches 10
    # We want to print a message 3 times without repeating "print("Send Message")" on separate lines. This prints the number 3 times along with the indexes. We can add +1 to turn it from 0,1,2 to 1,2,3
    print("Send Message", number, number * ".") """

""" successful = False
for number in range(3):
    print("Attempt")
    if successful:
        print("Successful")
        break
else:
    print("Attempted 3 times and failed") #This is called a for else statement. This will only be executed if this loop completes without an early termination """


""" #Nested Loops
for x in range(5):
    for y in range(3):
        print(f"({x}, {y})")  """

#Range Funtion
#It is an iterable object

for x in "Python":
    print(x)
#Each iteration will get one type and print it. 