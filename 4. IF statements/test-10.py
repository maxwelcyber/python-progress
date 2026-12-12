phone_price = 500000
customer_budget = False

if customer_budget:
    discount_price = phone_price * 0.1
else:
    discount_price = phone_price * 0.05
print(f"Customer discount inclusive is N{discount_price}")