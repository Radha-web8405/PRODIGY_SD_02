import random

print("Guessing Game")
print("I have selected a number between 1 and 100.")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed the correct number.")
            print(f"It took you {attempts} attempts to win.")
            break

    except ValueError:
        print("Please enter a valid number.")