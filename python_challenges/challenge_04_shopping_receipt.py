item1_name = input("Enter item 1 name: ")
item1_price = float(input(f"Enter {item1_name} price: "))

item2_name = input("Enter item 2 name: ")
item2_price = float(input(f"Enter {item2_name} price: "))

item3_name = input("Enter item 3 name: ")
item3_price = float(input(f"Enter {item3_name} price: "))

total = item1_price + item2_price + item3_price

print("\n---------------------") 
print(f" {item1_name}  ${item1_price:.2f}")
print(f" {item2_name}  ${item2_price:.2f}")
print(f" {item3_name}  ${item3_price:.2f}")
print("---------------------")
print(f" TOTAL  ${total:.2f}")
print("---------------------")
