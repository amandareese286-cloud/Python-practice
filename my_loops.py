import random
print("welcome to guess the number!")
print("the rules are simple. i will think of a number, and you will try to guess it.")
number= random.randint(1,10)
isguessright=False
while isguessright != True:
    guess = input("guess a number betwenn 1 and 10:")
    if int(guess) == number:
        print("you guessed {}. that is correct! you win!".format(guess))
        isguessright =True
    else:
        print("you guessed {}. sorry that isn't it. try again.".format(guess))
