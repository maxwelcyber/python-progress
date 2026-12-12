secret_number = 10
guess_count = 0
guess_limit = 5
while guess_count < guess_limit:
    try:
        guess = int(input("Guess No.: "))
    except ValueError:
        print("Stick to numbers")
        continue
    guess_count += 1
    if guess == secret_number:
        print("Congrats! You are correct!")
        break
    else:
        print("You guessed wrong!")