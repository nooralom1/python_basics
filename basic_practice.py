# # Day 1 – Python Basics
# # Topics: Variables, Input/Output, If-Else, Loops, Functions
# # Exercises:

# ##### Print your name, age, and favorite app in one sentence.
# name = "Md Noor-Alom Siddik"
# age = 15
# favoriteApp = "Edu Poribar"
# print(f"My Name is: {name}.\nI am {age} year's old.\nMy favorite App is: {favoriteApp}")

# ##### Take two numbers from user input and print their sum.
# num1 = 25
# num2 = 15
# print(num1+num2)

# ##### Check if a number is even or odd.
# num = 14
# if num %2 == 0:
#    print (num, "is even")
# else:
#    print (num, "is odd")

# ##### Print 1 to 10 even numbers using a loop.
# for i in range(10):
#  if i %2 == 0:
#    print (i) 

# ##### Write a function is_even(num) that returns True if number is even.
# def is_even(num):
#     return num % 2 == 0
# print(is_even(45))  
# print(is_even(20)) 





# # Day 2 – Lists & Loops
# # Topics: List, indexing, basic operations, loops
# # Exercises:

# #### Create a list of 5 numbers, print each number
# numbers = [5,10,20,15,8]
# for num in numbers:
#     print(num)

# ##### Sum all numbers in a list
# numbers = [10,10,10,10,10]
# total = 0
# for num in numbers:
#     total += num
# print("Sum =", total)

# ##### Find the maximum number in a list
# numbers = [202,505,101,303,404]
# bigger = numbers[0]
# for num in numbers:
#     if num > bigger:
#         bigger = num
# print("Maximum number is =>", bigger)

# ##### Create a list of squares of numbers from 1 to 10 using loop
# numbers = []
# for num in range(1,10):
#     numbers = num*num
#     print (numbers)

# ##### Reverse a list using loop
# numbers = [202, 505, 101, 303, 404]
# reverseNumbers = []
# for num in numbers:
#     reverseNumbers.insert(0, num)
# print(reverseNumbers)




# # Day 3 – Strings & String Manipulation
# # Topics: String slicing, concatenation, len, loops
# # Exercises:

# ##### Take a string input and print length
# data = "hello world"
# print (len(data))

# ##### Reverse the string
# data = "hello world"
# print (data[::-1])

# ##### Count vowels in a string
# data = "hello world"
# vowels = "aeiouAEIOU"
# count = 0
# for char in data:
#     if char in vowels:
#         count += 1
# print("Total vowels =", count)

# ##### Check if a string is a palindrome
# data = "lol"
# if data == data[::-1]:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# ##### Print each character of the string in a new line
# data = "hello world"
# for char in data:
#     print(char)