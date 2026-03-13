num1= float(input("first num "))
operator = (input("input +, -, *, /: "))
num2= float(input("second num "))

if operator  == "+":
    res = num1 + num2
elif operator=="-":
    res = num1-num2
elif operator == "*":
    res = num1 * num2
elif operator == "/":
    res = num1 / num2
else:
    res= "invalid math"

print(res)
