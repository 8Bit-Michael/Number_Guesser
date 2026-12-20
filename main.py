import random
print("Welcome to the Number Guesser game! Choose a difficulty level:")
level = input("""
            1. Easy mode - [1-12, 5 guesses]
            2. Medium mode - [1-25, 7 guesses]
            3. Hard mode - [1-50, 10 guesses]
""")
if level == "1":
    random_number = random.randint(1, 12)
    max_guesses = 5
elif level == "2":
    random_number = random.randint(1, 25)
    max_guesses = 7
elif level == "3":
    random_number = random.randint(1, 50)
    max_guesses = 10
else: 
    print("Invalid difficulty level. Please choose a valid option.")
    exit()

while True:
    guess = int(input("Guess a number: "))
    if guess > random_number and max_guesses > 0:
        print("Too high! Try again.")
        max_guesses -= 1
    elif guess < random_number and max_guesses > 0:
        print("Too low! Try again.")
        max_guesses -= 1
    elif max_guesses <= 0:
        print("Sorry, you've used all your guesses. The correct number was: " + str(random_number))
        break
    else:
        print("Congratulations! You guessed the correct number: " + str(random_number) + "!")
        break
