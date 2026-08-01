import random

secret = random.randint(1, 100)

while True:
    guess = int(input("Guess the number (1-100): "))

    if guess == secret:
        print("🎉 Correct! You won.")
        break
    elif guess < secret:
        print("Too Low!")
    else:
        print("Too High!")