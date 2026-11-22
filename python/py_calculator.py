import math

operator = input("Input your operator (+, -, *, /): ")
num1 = int(input("Input your the first number: "))
num2 = int(input("Input your the second number: "))

if operator == "+":
  result = num1 + num2
  print(f"{result}")
elif operator == "-":
  result = num1 - num2
  print(round(f"{result}"))
elif operator == "*":
  result = num1 * num2
  print(round(f"{result}", 3))
elif operator == "/":
  result = num1 / num2
  print(round(f"{result}", 3))
else:
  print(f"{operator} is not a valid operator. ")