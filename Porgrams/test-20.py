game = ""

while game.lower() != "quit":
    game = input("> ").lower()

    if game == "start":
        print("Welcome to the game!")
        name = input("What is your name? ")
        print(f"Hello, " + name + "! Type 'continue' to start :)")

    elif game == "continue":
        while True:
            try:
                qst1 = int(input("How many continents are there in the world? "))
            except ValueError:
                print("Please enter a number, thank you!")
                continue
            if qst1 == 7:
                print("That's correct! Type 'next' for second question")
                break
            else:
                print("Sorry, that's not correct. Try again!")

    if game == "quit":
        print(f"Thank you for playing! Have a great day.")
        break

    elif game == "next":
        while True:
            try:
                qst2 = int(input("How many states are there in Nigeria? "))
            except ValueError:
                print("Please enter a number, thank you!")
                continue

            if qst2 == 36:
                print("That's correct! Type 'quit' to exit.")
                break
            else:
                print("Sorry, that's not correct. Try again!")

    if game == "help":
        print('''   start - start game
    quit - stop game''')