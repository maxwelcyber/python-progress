from pip._internal.network import download

house_price = 1000000
buyer_credit = False

if buyer_credit:
    down_payment = house_price * 0.1
else:
    down_payment = house_price * 0.2
print(f"Buyers' down-payment: ${down_payment}")