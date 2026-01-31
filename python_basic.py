print("---This is a commit---")
print("Hello, World!")

print("---Creating Variables---")

x = 5
y = "John"

print(x)
print(y)

print("--- Casting ---")

x = str(3)     # z will be '3'
y = int(3)     # y will be 3
z = float(3)   # z will be 3.0

print (x)
print (y)
print (z)

print("--- Get the type ---")

x = 5
y = "John"

print(type(x))
print (type(y))

print("--- Many Values to multiplr vairables ---")

x, y, z = "orange", "Banana", "Cherry"

print (x)
print (y)
print (z)

print("--- One value to multiple variables ---")

x = y = z = "Orange"

print(x)
print(y)
print(z)

print("--- Unpack a collection ---")

fruits = ["apple", "banana", "Cherry"]
x , y, z = fruits
print(x)
print(y)
print(z)

print("--- Output Variables ---")

x = "Python"
y = "is"
z = "awesome"

print(x, y, z)
'''
print("--- error ---")

x = 5
y = "John"
print(x + y)'''

print("--- comma will work ---")

x = 5
y = "John"
print(x, y )

print("--- Type Converstion ---")

x = 1  #int
#convert from int to float:
a = float(x)

#Conert from float to int:
b = int(a)

#convert from int to complex:
c = complex(x)

print(a)
print(b)
print(c)

print(type(a))
print(type(b))
print(type(c))


print("--- Slicing Strings ---")

#Get the characters from position 2 to position 5 (not inculded):
b = "Hello, World!"
print(b[2:5])

#Get the characters from the start to position 5 (not included):
print(b[:5])

#Get the characters from the start to position 2 and all the way to end:
print(b[2:])

#Get the characters from: "o" in "world!" postions -5) To, but not inculded : "d" in "world!" (position -2)
print(b[-5:-2])

print("--- Modify Strings ---")

#The upper() METHOD RETURNS THE string in upper case:

a = " Hello, World! "
print(a.upper())

#The lower() METHOD RETURNS THE string in lower case:

print(a.lower())

#The strip() methd remove any whitespace from the beginning or the end:
print(a.strip())

#The replace() method replaces a string with another string:
print(a.replace("H", "J"))

print("--- Split String ---")


