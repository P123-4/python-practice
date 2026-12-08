# def welcome():
#     print("Welcome to VIT-AP!")
# for i in range (1,3):
#     welcome()

# def introduce(name):
#         print("My name is ",name)
# introduce("Alice")
# introduce("Bob")

# def check_even_odd(num):
#     if num % 2 == 0:
#         print(num, "is Even")
#     else:
#         print(num, "is Odd")
# check_even_odd(5)
# check_even_odd(10)
# check_even_odd(0)

# def find_largest(a, b, c):
#     largest = a
#     if b > largest:
#         largest = b
#     if c > largest:
#         largest = c
#     return largest
# print(find_largest(10, 20, 15))
# print(find_largest(5, 3, 8))
# print(find_largest(-1, -5, -3))

# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)
# print(factorial(5))
# print(factorial(0))
# print(factorial(1))

# def factorial(n):
#     if n ==0 or n == 1:
#         return 1
#     else:
#         result = 1
#         for i in range(1,n+1):
#             result = result * i
#         return result
# print(factorial(5))
# print(factorial(0))
# print(factorial(1))

def add_numbers(num1, num2):
    return num1 + num2
def subtract_numbers(num1, num2):
    return num1 - num2
def multiply_numbers(num1, num2):
    return num1 * num2
def divide_numbers(num1, num2):
    if num2 == 0:
        return "Error: Division by zero is not allowed."
    else:
        return num1 / num2
print(add_numbers(10, 5))
print(subtract_numbers(10, 5))
print(multiply_numbers(10, 5))
print(divide_numbers(10, 0))
