# a=int(input("Enter a number: "))
# b=int(input("Enter another number: "))
# option=input("Enter an operation (+, -, *, /): ")

# if option == "+":
#     print(a + b)
# elif option == "-":
#     print(a - b)
# elif option == "*":
#     print(a * b)
# elif option == "/":
#     if b != 0:
#         print(a / b)
#     else:
#         print("Error: Division by zero is not allowed.")
# else:
#     print("Invalid operation")

# a = int(input("Enter a number: "))
# if a % 2 == 0:
#     print(f"{a} is an even number.")  
# else:
#     print(f"{a} is an odd number.")

# a=int(input("Enter a number: "))
# last_digit = a % 10
# reverse = 0
# while a > 0:
#     reverse = (reverse * 10) + last_digit
#     a = a // 10
#     last_digit = a % 10
# print(f"The reverse of the number is: {reverse}")

# a, b, c = map(int, input("Enter three numbers separated by spaces: ").split())

# largest = max(a, b, c)

# if a == b and b == c:
#     print("There is no second-largest distinct number.")
# elif a == largest and b == largest:
#     print(c)
# elif a == largest and c == largest:
#     print(b)
# elif b == largest and c == largest:
#     print(a)
# else:
#     if a == largest:
#         second_largest = max(b, c)
#     elif b == largest:
#         second_largest = max(a, c)
#     else:
#         second_largest = max(a, b)
#     print(second_largest)
# n = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(n, "x", i, "=", n * i)

# number = int(input("Enter a non-negative integer: "))

# if number < 0:
# 	print("Factorial is not defined for negative numbers.")
# else:
# 	factorial = 1
# 	counter = 1
# 	while counter <= number:
# 		factorial *= counter
# 		counter += 1
# 	print(f"{number}! = {factorial}")

# number = int(input("Enter a number: "))
# sign = -1 if number < 0 else 1
# number = abs(number)
# reversed_number = 0

# while number > 0:
# 	last_digit = number % 10
# 	reversed_number = reversed_number * 10 + last_digit
# 	number //= 10

# print(f"Reversed number: {sign * reversed_number}")

number = int(input("Enter a number: "))
value = abs(number)
remaining = value
digit_count = 0
digit_sum = 0
reversed_number = 0

if remaining == 0:
	digit_count = 1
else:
	while remaining > 0:
		digit = remaining % 10
		digit_count += 1
		digit_sum += digit
		reversed_number = reversed_number * 10 + digit
		remaining //= 10

print(f"Number of digits: {digit_count}")
print(f"Sum of digits: {digit_sum}")
print(f"Palindrome: {'Yes' if value == reversed_number else 'No'}")

