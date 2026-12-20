'''
Data types are classifications that specify what kind of value a variable can store in Python.
'''
'''
1. Numeric Data Types

Numeric data types are used to store numerical values in Python.

Python has three numeric data types:

1. Integer (`int`)
- Stores whole numbers.
- Can be positive, negative or zero.
- Example: `10`, `-5`, `0`

2. Float (`float`)
- Stores decimal numbers.
- Example: `10.5`, `3.14`, `-2.5`

3. Complex (`complex`)
- Stores numbers with real and imaginary parts.
- Python uses `j` for the imaginary part.
- Example: `2 + 3j`, `5 + 4j`
'''
# Example programs
# int
x=29
print(x)
print(type(x))

# float
y=54.3
print(y)
print(type(y))

# complex
complex=15+28j
print(complex)
print(type(complex))

'''
2. Text Type

The text data type is used to store text values.

1. String (str)
- Used to store text or a sequence of characters.
- Strings can be enclosed in single quotes ('') or double quotes ("").
- Example: 'Python', "Hello World"
'''
# Example Program
# String
wow = "Python"
print(wow)
print(type(wow))

'''
3.Sequence Types

3. Sequence Types
Sequence types are used to store multiple values in an ordered collection.

Python has three main sequence types:
1. List (list)
- Stores multiple values in a single variable.
- Ordered and changeable (mutable).
- Allows duplicate values.
- Allow indexing as Neg and Pos
- Allow slicing
- Uses square brackets [].
- Example: [10, 20, 30]

2. Tuple (tuple)
- Stores multiple values.
- Allows different types of elements (int,float,list,complex,loop,repeat)
- Ordered and unchangeable (immutable).
- Allows duplicate values.
- Uses parentheses ().
- Example: (10, 20, 30)

3. Range (range)
- Represents a sequence of numbers.
- Commonly used in loops.
- Example: range(5) produces numbers from 0 to 4.
'''
# Example Programs:
# List[]
wow=[1,3,5,3,6,2,7,2,8]
print(wow)
print(type(wow))
'''
METHODS
append
extend
remove
pop
insert
index
'''
# append: add an element at the end of the list
wow=[3,4,2,5,2,"aiml"]
wow.append("cse")
print(wow)
# extend:Adds multiple elements from another iterable.
wow=[2,7,3,9,2,4]
wow.extend([99,67,12,43])
print(wow)
# remove: we can remove directly without involving the index value
wow=[1,34,8,2,8,0,"aiml"]
wow.remove("aiml")
print(wow)
#pop:we can remove elements from list usind index value.
# If no index is given, it removes the last element.
wow=[1,3,6,2,8,7,2]
wow.pop(5)
print(wow)
# insert: insert elements at a specified index.
wow=[223,6,8,2,44,5]
wow.insert(0,"aiml")
print(wow)
# index: Returns the index of the first occurrence of a specified value.
wow=[2,4,7,3,2,5]
print(wow.index(2))
'''
#OPERATIONS
1. sort()
2. reverse()
3. clear()
'''
# 1.sort():Sorts list elements in ascending order by default.
wow = [5, 2, 8, 1, 6]
wow.sort()
print(wow)
# For descending order:
wow=[1,2,3,4,5]
wow.sort(reverse=True)
print(wow)
# 2.reverse()
wow=[1,2,4,2,5]
wow.reverse()
print()
# 3.clear(): remove all elements from the list
wow=[1,42,7,2]
wow.clear()
print(wow)

'''
TUPLE 
'''
# Example
wow=(12,32,5,1,5,43)
print(wow)
print(type(wow))
# Built-in Functions Used with Tuples
wow=(23,12,45,23,1234,4)
print(len(wow))
print(max(wow))
print(min(wow))
print(sum(wow))
# Important Tuple Methods
wow=(2,3,2,4,2)
print(wow.count(3))
# index
wow=(4,2,1)
print(wow.index(1))
'''
# Important Tuple Operations
- Repetition (*)
- Iteration (for)
- Membership (in)
- Identity (is)

'''
# Example
wow1=(43,21,53,76,23,98)
wow2=(76,23,76,23,54,23)
# repetation (*)
print(wow1*4) 
# itration (for) 
for i in wow2:
    print(i)
# Membership (in)
print(wow1 in wow2)
# Identity (is)
print(wow1 is wow2)

no1=(1,2,3)
no2=(1,2,3)
print(no1 is no2)