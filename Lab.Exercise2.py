# Kris Rainiell D. Basco
# October 20, 2025
# This program simulates Point-of-Sales in a Snack Bar

print("<<<<<<<<<<<FINE DINING SNACK BAR>>>>>>>>>>>")
print("\t\tMenu for Today\n")

# Menu items with consistent decimal display
print(f"Hotdog: \t\t\tPHP {45.50:.2f}")
print(f"Hamburger: \t\t\tPHP {35.75:.2f}")
print(f"French Fries: \t\t\tPHP {25.85:.2f}")
print(f"Milk Shake: \t\t\tPHP {15.75:.2f}")

# Prices
hotdog_price = 45.50
hamburger_price = 35.75
frenchfries_price = 25.85
milkshake_price = 15.75

print("\n-----------------------------------------\n")
# Quantities
hotdog_quantity = int(input("Enter Quantity of Hotdog: "))
hamburger_quantity = int(input("Enter Quantity of Hamburger: "))
frenchfries_quantity = int(input("Enter Quantity of French Fries: "))
milkshake_quantity = int(input("Enter Quantity of Milk Shake: "))

# Computations
hotdog_total = hotdog_price * hotdog_quantity
hamburger_total = hamburger_price * hamburger_quantity
frenchfries_total = frenchfries_price * frenchfries_quantity
milkshake_total = milkshake_price * milkshake_quantity

gross = hotdog_total + hamburger_total + frenchfries_total + milkshake_total
vat = gross * 0.20
total = gross + vat
total_items_sold = hotdog_quantity + hamburger_quantity + frenchfries_quantity + milkshake_quantity

print("\n<<<<<<<<<<<<<<>>>>>>>>>>>>>>>>>>>>>>>>>>\n")

# Receipt display
print(f"Hotdog: \tPHP {hotdog_price:.2f} x {hotdog_quantity} = PHP {hotdog_total:.2f}")
print(f"Hamburger: \tPHP {hamburger_price:.2f} x {hamburger_quantity} = PHP {hamburger_total:.2f}")
print(f"French Fries: \tPHP {frenchfries_price:.2f} x {frenchfries_quantity} = PHP {frenchfries_total:.2f}")
print(f"Milk Shake: \tPHP {milkshake_price:.2f} x {milkshake_quantity} = PHP {milkshake_total:.2f}")

print()
print(f"Gross Price: \t\t\t\b\b= PHP {gross:.2f}")
print(f"w/ VAT (20%): \t\t\t\b\b= PHP {vat:.2f}")
print(f"Total Price: \t\t\t\b\b= PHP {total:.2f}")

print()
amount = float(input("Amount Tendered: \t\t\b\bPHP "))
change = amount - total
print(f"Your Change is: \t\t\b\b= PHP {change:.2f}")

print ("\t\t\t\t\b\bvvvvvvvvvvvv")
print ()
print(f"Number of Items Sold: {total_items_sold} items")

print()
print("***********THANK YOU AND COME AGAIN************")
