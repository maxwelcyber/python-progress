phone_price = 300000
expected_budget = 280000

customer_budget = int(input("Customer budget: "))
if customer_budget < expected_budget:
    discount_price = 5
elif customer_budget == expected_budget:
    discount_price = 3
elif customer_budget < phone_price:
    discount_price = 2
else:
    discount_price = 0

discount_amount = phone_price * discount_price / 100
total_price = phone_price - discount_amount

print(f"Total price: discount {discount_price}%, to pay {total_price}")