import math

car_price = 40000000
budget = 35000000

customer_budget = int(input("Enter available budget: "))

if customer_budget < budget:
    discount_given = 10
elif customer_budget == budget:
    discount_given = 5
elif customer_budget >= car_price:
    discount_given = 0
else:
    discount_given = 3

discount_amount = car_price * discount_given / 100
total_amount = customer_budget + discount_amount
print(f"Customer total cost {math.floor(total_amount)}, discount given {discount_given}%")