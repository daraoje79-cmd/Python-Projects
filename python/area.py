import math 

radius = int(input("what is the radius of the circle: "))
calculation = math.pi * pow(radius, 2)

result = round(calculation, 2)
print(f"The area of the circle is {result}cm^2")