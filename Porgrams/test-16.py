name_character = len(input("What is your name? "))
character = name_character

if character < 10:
    print("Name must be at least 10 characters long")
elif character > 30:
    print("Name can be maximum of 30 characters long")
else:
    print("Everything is OK")