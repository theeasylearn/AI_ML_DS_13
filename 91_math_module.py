import math 
weight = float(input("What is your weight"))
print(f"your weight is {weight}")

print("floor value ",math.floor(weight))
print("ceil value ",math.ceil(weight))
print("Truncated value",math.trunc(weight)) 
print("Absolute value ",math.fabs(weight))
print("sign of weight copied from -1",math.copysign(weight,-1))
print(f"factorial of 5",math.factorial(round(5)))
print("fractional and integer part displayed separately ",math.modf(weight))
