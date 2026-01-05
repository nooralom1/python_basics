# test.py
print("Hello beeb! Python is ready.")

# Numbers
a = 10       # int
b = 3.14     # float

# Strings
name = "beeb"
greeting = "Hello " + name

# Boolean
is_happy = True

print(a, b, name, greeting, is_happy)


name = "Md Noor-Alom Siddik"
age = 22
print("Hello", name, "you are", age, "years old")

num = 15
if num > 0:
    print("Positive")
elif num == 0:
    print("Zero")
else:
    print("Negative")


for i in range(10):
    print(i)

def add(a, b):
    return a + b

print(add(5, 50))