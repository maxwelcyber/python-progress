game = ""

while game.lower() != "quit":
    game = input("> ").upper().lower() 

    if game == "start":
        name = input("What is your name? ")
        print(f"Welcome to my game {name}!")
        print(f"{name} type 'Continue' to resume.")

    elif game == "continue":
        while True:
            try:
                qst1 = int(input("What year did Nigeria gain her Independence? "))
            except ValueError:
                print("Please enter a number/year.")
                continue
            if qst1 == 1960:
                print(f'''Nigeria gained her Independence {qst1}, Correct!
Type 'next' for question 2.''')
                break
            else:
                print("That's wrong, please try again...")

    if game == "next":
        while True:
            try:
                qst2 = int(input('''How many bones are there in the human body? 
(a) 210   (b)206   (c)200   (d)270
'''))
            except ValueError:
                print("Please enter a number.")
                continue
            if qst2 == 206:
                print(f'''there are {qst2} bones in the human body.
Type '3' for the next question.''')
                break
            else:
                print("That's wrong, please try again...")

    if game == "3":
        while True:
            try:
                qst3 = int(input("How many days are there in a year? "))
            except ValueError:
                print("Please enter a number.")
                continue
            if qst3 == 365:
                print(f'''there are {qst3} days in a year. Correct!
Type, 4 for the next question.''')
                break
            else:
                print("That's wrong, please try again...")

    if game == "4":
        while True:
            qst4 = input("What is the name of Nigeria's current President? [First name, then last name]? President ").lower()
            if "tinubu" in qst4:
                print(f'''Nigeria's current president is '{qst4})' 
Type '5' for next question.''')
                break
            else:
                print("That's wrong, please try again...")
    if game == "5":
        while True:
            qst5 = input("Who is the current president of United States of America? President ").lower()
            if "trump" in qst5:
                print(f'''{qst5} is the current president of the United States of America.
Type '6' for next question.''')
                break
            else:
                print("That's wrong, please try again...")
    if game == "6":
        while True:
            try:
                qst6 = int(input('''How many fingers are there on the human body?
    (a) 10   (b) 20   (c) 30   (d) 4
> '''))
            except ValueError:
                print("Please enter a number.")
                continue
            if qst6 == 10:
                print(f'''There are {qst6} fingers on the human body.
Type 'quit' to exit the game.''')
                break
            else:
                print("That's wrong, please try again...")
    if game == "help":
        print('''
start - To start the game
quit - To exit the game''')
    elif game == "h":
            print('''start - To start the game
quit - To exit the game''')
    if game == "quit":
        print("Thank you for playing!")
        break
