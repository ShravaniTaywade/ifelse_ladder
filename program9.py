purchase = float(input("Enter purchase amount: "))


if purchase < 1000:
    discount = 0
elif purchase >= 1000 and purchase <= 4999:
    discount = 5
elif purchase >= 5000 and purchase <= 9999:
    discount = 10
elif purchase >= 10000 and purchase <= 19999:
    discount = 20
else:
    discount = 30


discount_amount = (discount / 100) * purchase
final_amount = purchase - discount_amount

print("Discount Applied:", discount, "%")
print("Final Amount to Pay: ₹", final_amount)
