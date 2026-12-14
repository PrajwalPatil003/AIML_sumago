# 10. Profit or loss
cost_price = int(input("Cost price: "))
selling_price = int(input("Selling price: "))

if selling_price > cost_price:
    print("Profit:", selling_price - cost_price)
elif selling_price < cost_price:
    print("Loss:", cost_price - selling_price)
else:
    print("No profit, no loss")