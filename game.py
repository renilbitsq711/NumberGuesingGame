import random


num = random.randint(1,100)
guess = int(input("guess the number (1-100) : "))

if guess == num:
    print("correct!!!")
