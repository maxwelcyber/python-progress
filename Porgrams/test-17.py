user_weight = int(input("Please enter your weight: "))
pounds_kilos = input("Lbs(L) or Kg(K): ")

if pounds_kilos.upper() == "K":
    total_L = user_weight * 2.204
    print(f"You are {round(total_L)} pounds")
else:
    total_k = user_weight * 0.453
    print(f"You are {round(total_k)} kilos")