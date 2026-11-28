import random

MAX_ATTEMPTS = 7


def play():
    secret = random.randint(1, 100)
    attempts = 0

    while attempts < MAX_ATTEMPTS:
        try:
            guess = int(input("Guess from 1 - 100: "))
        except ValueError:
            print("Please enter a number.")
            continue
        attempts +=1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You took {attempts} tries.")
            return
    print(f"Out of tries! The number was {secret}.")
while True:
    play()
    again = input("Play again? (y/n): ")
    if again != "y":
        break