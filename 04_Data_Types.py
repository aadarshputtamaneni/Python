"""
Text Type:	str
Numeric Types:	int, float, complex
Sequence Types:	list, tuple, range
Mapping Type:	dict
Set Types:	set, frozenset
Boolean Type:	bool
Binary Types:	bytes, bytearray, memoryview
None Type:	NoneType
"""

## Text Type:
# String 
f = '123'
print(type(f))
print(f)
print(type(f))

g = 'Hello World'
print(g)
print(type(g))

h = 'Today\'s weather is nice'
print(h)
print(type(h))

i = """
- Python is case-sensitive which means python treats A and a as different
- To comment a line of code in python, we use: # -> Single line comment
"""
print(i)
print(type(i))


## Numeric Types:
# Integer
a = 1
print(a)
print(type(a))  ##Type function tell us the type of data or data type.

# Float
b = 2.5
print(b)
print(type(b))

# Complex
c = 2 + 3j
print(c)
print(type(c))

# Boolean Datatype
d = True
print(d)
print(type(d))

e = False
print(e)
print(type(e))