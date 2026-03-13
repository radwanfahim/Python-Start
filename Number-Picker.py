import random

number =random.randint(1,5)
attempts = 0

print('Guess the number 1-5')

while True:
    guess = int(input("Your number: "))
    attempts+= 1

    if guess <number:
        print("Too low")
    elif guess > number:
        print('Too high')
    else:
        print(f"Correct! {attempts}")
        break