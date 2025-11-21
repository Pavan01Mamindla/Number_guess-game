import random

def number_guess():
    number = random.randint(1, 100)
    tries = 0

    print("I picked a number between 1 and 100. Try to guess it!")

    while True:
        guess = int(input("Your guess: "))
        tries += 1

        if guess < number:
            print("Higher!")
        elif guess > number:
            print("Lower!")
        else:
            print(f"Correct! You guessed it in {tries} tries.")
            break

number_guess()      
