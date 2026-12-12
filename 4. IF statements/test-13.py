import math
bags_cost = 50000
must_budget = 47000

customer_budget = int(input("Enter your budget: N"))

if customer_budget < must_budget:
    discount_given = 7
elif customer_budget == must_budget:
    discount_given = 4
elif customer_budget >= bags_cost:
    discount_given = 0
else:
    discount_given = 2

discount_amount = bags_cost * discount_given / 100
total_cost = customer_budget + discount_amount
print(f'''
Customer's total bill is N{math.ceil(total_cost)}
discount given {discount_given}%''')