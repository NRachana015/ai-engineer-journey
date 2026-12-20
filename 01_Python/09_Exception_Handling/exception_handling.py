'''
Exception handling is a mechanism used to handle runtime errors in a program so that the program does not terminate unexpectedly.
'''
# Example for exception handling
# a=10
# b=0
# print(a/b)
# OUTPUT: ZeroDivisionError

'''
TYPES OF ERRORS
- Syntax Error: Occurs when Python syntax rules are violated.
- Runtime Error (Exception): Occurs while the program is running.
- Logical Error: Program runs but produces an incorrect result.
'''
'''
3. Exception Handling Keywords
Keyword	        Purpose
try            	Contains code that may cause an exception
except      	Handles the exception
else        	Executes if no exception occurs
finally     	Executes whether an exception occurs or not
raise	        Manually raises an exception
'''
'''
# Basic Syntax
try:
    # code
except:
    # handle the code

'''

# Handle division by zero.
try:
    a=int(input("enter a number"))
    b=int(input("enter b nnumber"))
    print(int(a)/int(b))
except ZeroDivisionError:
    print("division by zero")

# Handling ValueError.
try:
    a=int(input("enter a number"))
except ValueError:
    print("Invalid input")

# Multiple Exceptions
try:
    a=int(input("enter a number"))
    b=int(input("enter b number"))
    print(a/b)
except ValueError:
    print("Indavid input")
except ZeroDivisionError:
    print("divided by zero")

# TypeError
a=10
b="divya"
print(a+b)