# Odd even Check
num = float(input("pick your num "))

if(num % 2 == 0):
    print("num is even", num)
else:
    print("num is odd", num)

# Largest of Three Numbers
num1= float(input("first num "))
num2= float(input("second num "))
num3= float(input("third num "))

large = max(num1 , num2 ,num3)

print(large)

# Sum of Numbers from 1 to N
num = int(input("N num "))

calc = num*(num+1)//2

print(calc)

# Multiplication Table
num = int(input("num "))

for x in range(1,11):
    n = num* x
    print(f"{num} X {x}= {n}")

# Count Vowels in a Word
letter = input("enter a word ")

vowels_count = 0

for x in letter:
    if x.lower() in ['a','e','i','o','u']:
        vowels_count +=1

print(vowels_count)

# Reverse a String
text = input('enter a text ')

print(text[::-1])

# Find Factorial
