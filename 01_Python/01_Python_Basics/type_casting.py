'''
1. What is Type Casting?
Type casting is the process of converting one data type into another.

2.Types of type casting
A. Implicit Type Casting

# Example
'''
a=90
b=90.4
c= a+b
print(c)
print(type(c))

'''
B. Explicit Type Casting

Function	Conversion
int()	Converts to integer
float()	Converts to float
str()	Converts to string
bool()	Converts to Boolean
list()	Converts to list
tuple()	Converts to tuple
set()	Converts to set
dict()	Creates a dictionary from suitable key-value pairs
'''
# Example
# str to int
a="12"
b=int(a)
print(b)
print(type(b))

# int to str
a=34
b=str(a)
print(b)
print(type(b))

# int to float
a=21
b=float(a)
print(b)
print(type(b))

# float to int
a=23.32
b=int(a)
print(b)
print(type(b))

a="56"
b=45
c= int(a) +b
print(c)
print(type(c))

# list to tuple
a=[433,23,53,32]
b= tuple(a)
print(b)

# tuple to list
a=(23,43,4,23243,543)
b=list(a)
print(b)

# str to list
a="rachnasoni"
b=list(a)
print(b)

# tuple to set
a=(32,5,23,54,56)
b=set(a)
print(b)

# list to tuple and tuple to list of set
a = [1, 2, 2, 3, 4]
b = tuple(a)
c = list(set(b))
print(b)
print(c)

# int to comple
a=100
b=complex(a)
print(b)