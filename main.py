import random

def computer_guess_number(low, high):
    """Computer tries to guess the user's number between low and high."""
    print(f"Think of a number between {low} and {high} (inclusive).")
    input("Press Enter when you're ready...")

    attempts = 0
    while True:
        guess = random.randint(low, high)
        attempts += 1
        print(f"My guess is: {guess}")
        feedback = input("Is it correct (c), too low (l), or too high (h)? ").strip().lower()

        if feedback == 'c':
            print(f"Yay! I guessed your number {guess} in {attempts} attempts.")
            break
        elif feedback == 'l':
            low = guess + 1
        elif feedback == 'h':
            high = guess - 1
        else:
            print("Invalid input. Please respond with 'c', 'l', or 'h'.")

computer_guess_number(1, 100)
