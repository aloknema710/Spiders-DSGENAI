import random
num = random.randint(1,10)

tries = 0
while True:
    guess = int(input("Please guess your number: "))

    if num == guess:
        tries += 1
        print(f"You guessed it right in {tries} try!")
        break
    else:
        tries += 1
        print("You guessed it wrong!")