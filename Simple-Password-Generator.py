import random
import string

length = int (input('Enter your password length: '))

lett = string.ascii_letters
num = string.digits
symb = string.punctuation

char = lett +num+ symb


password = "".join(random.choice(char) for i in range(length))

print(password)