name = input("Enter your name: ")

lists = '''
------------------ ITEMS AVAILABLE ------------------
rice   rs 10/kg
sugar  rs 8/kg
oil    rs 100/litre  
bread  rs 20/loaf
milk   rs 30/litre
eggs   rs 5/egg
----------------------------------------------------
'''

items = {
    'rice': 10,
    'sugar': 8,
    'oil': 100,
    'bread': 20,
    'milk': 30,
    'eggs': 5
}

pricelist = []
totalprice = 0
tax_rate = 0.05   # 5% tax

while True:
    option = input("\nPress 1 to show items or 2 to exit: ")
    
    if option == '2':
        print("\nThank you for shopping!")
        break

    elif option == '1':
        print(lists)

        while True:
            inp1 = input("To buy press 1 or press 2 to finish shopping: ")

            if inp1 == '2':
                break

            elif inp1 == '1':
                item = input("Choose your item: ").lower()

                if item in items:
                    while True:
                        quantity_input = input("Enter quantity: ")
                        if quantity_input.isdigit():
                            quantity = int(quantity_input)
                            break
                        else:
                            print("Please enter a valid number.")

                    price = items[item] * quantity
                    pricelist.append((item, quantity, price))
                    totalprice += price

                else:
                    print("Item not found!")

        # BILL PRINTING
        if totalprice > 0:
            print("\n================ SUPERMARKET BILL ================")
            print("\n                    AGIRIPALLI                      ")
            print(f"Name: {name}")
            print("--------------------------------------------------")
            print("items\t\tquantity\t\tPrice")
            print("--------------------------------------------------")

            for item, qty, price in pricelist:
                print(f"{item}\t\t {qty}\t\t\tRs {price}")

            tax = totalprice * tax_rate
            finalprice = totalprice + tax

            print("--------------------------------------------------")
            print(f"                   Total Amount : Rs {totalprice}")
            print(f"Tax (5%)                        : Rs {tax:.2f}")
            print("--------------------------------------------------")
            print(f"                   Final Amount : Rs {finalprice:.2f}")
            print("--------------------------------------------------")
            print("Thank you for shopping with us! 😊")
        else:
            print("No items purchased.")

