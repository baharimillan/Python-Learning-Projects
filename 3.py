price = input("enter your price: ")
discount = input("enter your discount: ")
price = float(price)
discount = float(discount)
discount = price * discount / 100
# price = price - discount
price -= discount
print("price with discount: ", price)
