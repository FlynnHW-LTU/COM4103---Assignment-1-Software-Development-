itemPrice = float(input("Enter the item price: ")) 

#Tax is 20% of the item
itemTax= itemPrice*0.2
itemTotalPrice = itemPrice + itemTax

#Print out the prices
print("Tax on the item is", itemTax)
print("Total item price is",itemTotalPrice)

#Take user input for amount
itemAmount = int(input("How many do you want?: "))
totalAmount = itemTotalPrice * itemAmount

#Print final total.
print(f"Your total will be {totalAmount}.")