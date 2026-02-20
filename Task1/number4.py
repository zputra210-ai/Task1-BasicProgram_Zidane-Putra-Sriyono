Item_Price = int(input("Item Price: "))
Discount = 0.1

if(Item_Price >= 100000):
    TotalPrice = Item_Price - (Item_Price * Discount)
elif(Item_Price < 100000):
    TotalPrice = Item_Price

print("Total Price", TotalPrice)