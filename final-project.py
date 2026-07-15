items = []
categories = []
quantities = []

print("+++++++++++++++++++++++++++++++++++++++++++++++")
print("    Welcome to the Inventory List Analyzer!    ")
print("+++++++++++++++++++++++++++++++++++++++++++++++")
while True:
    print("------Enter What You Want To Do------")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. View Inventory")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        while True:
            item = input("Enter item name: ")
            category = input("Enter category: ").lower()
            quantity = int(input("Enter quantity: "))
            items.append(item)
            categories.append(category)
            quantities.append(quantity)
            more = input("Do you want to add more items? (y/n): ")
            if more == "n":
                break
    elif choice == 2:
        if len(items) == 0:
            print("Inventory is empty.")
        else:
            remove_item = input("Enter item name to remove: ")
            if remove_item in items:
                index = items.index(remove_item)

                items.remove(remove_item)
                categories.remove(categories)
                quantities.remove(quantities)
                print("Item removed successfully.")
            else:
                print("Item not found.")
    elif choice == 3:
        if len(items) == 0:
            print("Inventory is empty.")
        else:
            print("\n========== CURRENT INVENTORY ==========")
            print("Item\tCategory\tQuantity")
            for i in range(len(items)):
                print(f"{items[i]}\t{categories[i]}\t\t{quantities[i]}")
            print("\n========== INVENTORY SUMMARY ==========")
            print("\nTotal Different Items:", len(items))
            total_quantity = sum(quantities)
            print("Total Quantity in Stock:", total_quantity)
            average = total_quantity / len(items)
            print("Average Quantity per Item:", round(average, 2))
            max_index = quantities.index(max(quantities))
            print("Most Stocked Item:", items[max_index], f"({quantities[max_index]} units)")
            min_index = quantities.index(min(quantities))
            print("Least Stocked Item:", items[min_index], f"({quantities[min_index]} units)")
            print("Unique Categories:", set(categories))
    elif choice == 4:
        print("Thank you for using Inventory List Analyzer.")
        break
    else: