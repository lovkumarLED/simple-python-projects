cart_data = {
    "present_items" : {"Soap" : {"quantity" : 10, "price" : 25}, "Shampoo" : {"quantity" : 15, "price" : 50}, "Toothpaste" : {"quantity" : 6, "price" : 40}, "Shaving_gel" : {"quantity" : 8, "price" : 30}},
    "total_cost_shop" : 0,
    "total_cost_cart" : 0,
    "removed_items" : {},
    "cart_items" : {},
    "discount_list" : []
}

def clean_input(prompt):
    return input(prompt).strip()

def check_int(prompt, min = None, max = None ):
    """Keep asking until the user types a whole number within the allowed range."""
    while True:
        try:
            number = int(input(prompt))
            # min/max can be None (meaning "no limit"), so we only enforce a bound when it's set.
            if (min is None or number >= min) and (max is None or number <= max):
                return number
            else:
                print(f"Invalid input. Please enter a number between {min} and {max}.")
                print("______________________________")
                continue
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            print("______________________________")
            
def check_string(prompt):
    """Keep asking until the user types letters only (spaces allowed between words)."""
    while True:
        string = clean_input(prompt)
        
        if string.replace(" ","").isalpha() and string != "":
            return string
        else:
            print("Invalid input, Please Enter valid strings.")
            print("______________________________")
        
def check_float(prompt, min = None, max = None):
    """Keep asking until the user types a decimal number within the allowed range."""
    while True:
        try:
            number = float(input(prompt))
            if (min is None or number >= min) and (max is None or number <= max):
                    return number
            else:
                print(f"Invalid input, Please enter a number between {min} and {max}.")
                print("______________________________")
                continue
        except ValueError:
            print("Invalid input, Please enter a valid number.")
            print("______________________________")
            
def check_choice(prompt, choices):
    """Keep asking until the user types one of the allowed choices (case-insensitive)."""
    while True:
        choice = clean_input(prompt).lower()
        
        if choice in choices:
            return choice
        else:
            print(f"Invalid input. Please enter one of the following: {', '.join(choices)}.")
            print("______________________________")
        

def check_items_quantity(prompt, item, dictionary):
    """
    One gate for "is this item available + how many" so every add/remove flow
    agrees on the rules. Returns a mixed 2-tuple on purpose:
      (True, quantity)    -> caller moves that many units
      (False, reason_str) -> caller just prints and skips
    Dictionary identity (not a flag) tells us shop vs cart, so the out-of-stock
    wording is correct on each side.
    """
    if item not in dictionary:
        # `is` (identity, not ==) tells shop vs cart: callers pass the actual dict
        # object, never a copy, so matching the object itself picks the right
        # out-of-stock wording.
        return False, f"Sorry, '{item}' {' we are out of stock' if dictionary is cart_data['present_items'] else 'you had nothing left in the cart'}."
    
    available_quantity = dictionary[item]["quantity"]   
    
    if available_quantity == 0:
        return False, f"Sorry, '{item}' don't have any units available."
    
    quantity = check_int(f"{prompt} (available: {available_quantity}): ", min = 1, max = available_quantity)
    
    return True, quantity


def add_items_in_shop():
    while True:
        value = check_int("How many items do you want to add in the shop? (1 - max 15) : ",min = 1, max = 15)
        for i in range(value):
            print("_____________ADD ITEMS_IN_SHOP_______________")
            
            while True:
                item = check_string("Enter the name of the item: ").capitalize()
                
                if item in cart_data["present_items"]:
                    print(f"Item '{item}' already exists in the shop. add something new.")
                    print("______________________________")
                else:
                    break
            
            quantity = check_int("Enter the quantity of the item(1-100): ",min = 1, max = 100)
            price = check_float("Enter the price of the item(1-1000): ", min = 1, max = 1000)
            
            cart_data["present_items"][item] = {"quantity" : quantity, "price" : price}
        
        print("Items added successfully in the shop.")
        print("______________________________")
        
        calculate_total(cart_data["present_items"]) 
        
        choice = check_choice("Do you want to add more items? (yes/no): ", ["yes", "no"])
        if choice == "yes":
            continue
        else:
            return
        
def add_the_operation(prompt, source_dict, target_dict):
    """
    Mover pattern: "take items from source, give them to target".
    Shared by remove-from-shop so validation and printing live in one place.
    `prompt` is also the verb in the messages, so we synthesize its past tense
    from that same word instead of hard-coding a verb for each operation.
    """
    while True:
        if source_dict == {}:
            print("There are no items in the shop.")
            print("______________________________")
            return
        print(f"_________________{prompt.upper()}_________________")
        
        # Snapshot the keys before any pop: as source_dict shrinks, these
        # index->name mappings stay stable for both the print loop and the pop loop.
        item_list = list(source_dict.keys())
        past=prompt
        # Synthesize past tense from the verb: drop a trailing 'e' first so
        # "remove"->"removed" (not "removeed"); "add"->"added", "restock"->"restocked".
        formatted_past = past[:-1] + 'ed' if past.endswith('e') else past + 'ed'
        
        for index, item in enumerate(item_list, start = 1):
            data = source_dict[item]
            print(f"{index}. Item: {item} - Quantity: {data['quantity']}, Price:{data['price']}")

        choices =take_multiple_inputs(f"Enter the index of the items you want to {prompt} from the shop\n (enter like '1 2 3') (Enter within 1 to {len(source_dict)}):", source_dict)
        
        # Reverse order + 0-based shift: pop the HIGHEST index first so removing
        # items never shifts the positions of the lower ones still to process;
        # index-1 turns the 1-based menu number into a list position.
        for index in sorted(choices, reverse = True):
                item = item_list[index - 1]
                target_dict[item] = source_dict.pop(item)
                print(f"Item '{item}' has been {formatted_past} successfully.")
        
        print("______________________________")
        calculate_total(source_dict)
        
        if source_dict:
            decision = check_choice(f"Do you want to {prompt} more items? (yes/no): ", ["yes", "no"])
            if decision == "yes":
                continue    
            else:
                return
                
def take_multiple_inputs(prompt, my_dict):
    """
    Collect several indexes in one line ("1 3 5") instead of one-by-one.
    The whole string must be digits so junk is rejected before range-checking,
    and chosen_indexes is a set so a repeated index never processes the same
    item twice.
    """
    while True:

        string = clean_input(prompt)
        choice_split = string.split()
        
        if choice_split and all(num.isdigit() for num in choice_split):
            chosen_indexes = set(int(num) for num in choice_split)
            
            is_valid = True
            
            for number in chosen_indexes:
                if number < 1 or number > len(my_dict):
                    print("There is an invalid index in your input. Please enter valid indexes.")
                    print("______________________________")
                    is_valid = False
                    break
                
            if not is_valid:
                continue
            
            return chosen_indexes
        
        else:
            print("Invalid input. Please enter valid indexes separated by spaces.")
            print("______________________________")
            continue
        
def restock_items(dictionary):
    """
    Add more units to existing shop/cart items. The intended job of the
    `if "total_cost" in ...` block is to keep a CART item's total_cost in step
    with its new quantity, so the per-unit figure the rest of the program
    relies on stays correct.
    """
    if not dictionary:
        print(f"There are no items in the {"shop" if dictionary == cart_data["present_items"] else "cart"} to restock.")
        print("______________________________")
        return
    
    print("_____________RESTOCK ITEMS_IN_SHOP_______________")
    show_items(dictionary, f"items in the {'shop' if dictionary == cart_data['present_items'] else 'cart'} to restock")
    
    choices = take_multiple_inputs(f"Enter the index of the items you want to restock in the shop\n\n (enter like '1 2 3') (Enter within 1 to {len(dictionary)})", dictionary)
    
    item_list = list(dictionary.keys())

    # Reverse-pop trick — see add_the_operation for the why (highest index first).
    for index in sorted(choices, reverse = True):
        item = item_list[index-1]
        
        quantity = check_int(f"Enter the quantity of '{item}' you want to restock(1-50): ", min = 1, max = 50)
        decision = check_choice(f"Do you want to restock '{item}' with {quantity} quantity? (yes/no): ", ["yes", "no"])
        if decision == "no":
            continue
        
        
        # Cart rows keep a running total_cost (not a per-unit price), so adding
        # units must top it up to match — else totals, GST, and discounts read a
        # stale figure. Test the ROW (`dictionary[item]`), never the name string,
        # so shop rows (no total_cost key) correctly skip this whole block.
        if "total_cost" in dictionary[item]:
            unit_price = dictionary[item]["total_cost"] / dictionary[item]["quantity"]
            dictionary[item]["total_cost"] += unit_price * quantity
        
        dictionary[item]["quantity"] += quantity
        print(f"Item '{item}' has been restocked successfully.")
    show_items(dictionary, f"items in the {"shop" if dictionary == cart_data["present_items"] else "cart"} to restock")
        
    print("______________________________")
    calculate_total(dictionary)
    
def restock_menu():
    print("_____________RESTOCK MENU_______________")
    
    while True:
        print("1. Restock items in the shop.\n2. Restock items in the cart.\n3. Exit.")
        
        choice = check_int("Enter your choice (1-3): ", min = 1, max = 3)
        
        if choice == 1:
            restock_items(cart_data["present_items"])   
        
        elif choice == 2:
            restock_items(cart_data["cart_items"])
            
        elif choice == 3:
            return
    
def show_items(dictionary, title):
    print(f"\t(_________{title.upper()}__________)")
    
    for index, item in enumerate(dictionary, start = 1):
        data = dictionary[item]
        # Shop rows hold `price`, cart rows hold `total_cost` — sniff which key
        # exists so this one print line works for both shop inventory and the cart.
        print(f"{index}. Item: {item} - Quantity: {data['quantity']}, {'Price: ' + str(data['price']) if "price" in data else 'Total Cost: ' + str(data["total_cost"])}")
        
def add_items_in_cart():
    """
    Move units from shop to cart. Shop rows keep a per-unit `price`; cart rows
    keep a running `total_cost`, so re-adding the same item must ADD onto its
    existing quantity/total_cost rather than overwrite it.
    """
    if not cart_data["present_items"]:
            print("There are no items available in the shop.")
            print("______________________________")
            return
    while True:
        # Every shop row is qty 0 -> the whole inventory is already in the cart,
        # so stop instead of looping on an empty shop forever.
        if all( item_info["quantity"] == 0 for item_info in cart_data["present_items"].values()):
            print("All the items from shop are already added in the cart. add new items in shop to add more in cart.")
            break
        
        print("_____________ADD ITEMS_IN_CART_______________")
        show_items(cart_data["present_items"], "AVAILABLE ITEMS")
        
        item_list = list(cart_data["present_items"].keys())
        
        choices =  take_multiple_inputs(f"Enter the index of the items you want to add in the cart\n (enter like '1 2 3') (Enter within 1 to {len(cart_data['present_items'])}): ", cart_data["present_items"])

        # Reverse-pop trick — see add_the_operation for the why (highest index first).
        for index in sorted(choices, reverse = True):
            item = item_list[index - 1]
            is_valid, quantity_or_message = check_items_quantity("Enter the quantity of the item you want to add in the cart: ",item, cart_data["present_items"])
            
            if not is_valid:
                print(quantity_or_message)
                print("______________________________")
                continue

            cost = cart_data["present_items"][item]["price"] * quantity_or_message
            
            decision = check_choice(f"add {quantity_or_message} '{item}' in the cart? (yes/no): ", ["yes", "no"])
            if decision == "yes":
                cart_data["present_items"][item]["quantity"] -= quantity_or_message
                # Re-adding an item already in the cart: add onto its running total_cost,
                # don't replace it (cart stores a running total, not a per-unit price).
                if item in cart_data["cart_items"]:
                    cart_data["cart_items"][item]["quantity"] += quantity_or_message
                    cart_data["cart_items"][item]["total_cost"] += cost
                else:
                    cart_data["cart_items"][item] = {"quantity" : quantity_or_message, "total_cost" : cost}
                
                print(f"item '{item}' with quantity {quantity_or_message} has been added in the cart successfully.")
                print("______________________________")
                
        calculate_total(cart_data["cart_items"])
        if all( item_info["quantity"] == 0 for item_info in cart_data["present_items"].values()):
            print("All the items from shop are already added in the cart. and new items in shop to add more in cart.")
            break
        
        choice = check_choice("Do you want to add more items in the cart? (yes/no): ", ["yes", "no"])
        if choice != "yes":
            break

def remove_items_from_cart():
    """
    Put units back from the cart. Because cart rows only keep total_cost, we
    re-derive the unit price and slice off exactly what was removed (no
    rounding drift). Items dropping to qty 0 leave the cart, and any
    "Specific item" discount keyed to that name is dropped too, so the
    discount list never points at an item that's no longer there.
    """
    if not cart_data["cart_items"]:
        print("There are no items in the cart to remove.")
        print("______________________________")
        return
    
    while True:
        print("_____________REMOVE ITEMS_FROM_CART_______________")
        show_items(cart_data["cart_items"], "AVAILABLE ITEMS IN CART")
        
        item_list = list(cart_data["cart_items"].keys())
            
        choices = take_multiple_inputs(f"Enter the index of the items you want to remove from the cart\n (enter like '1 2 3') (Enter within 1 to {len(cart_data['cart_items'])}): ", cart_data["cart_items"])
        
        for index in sorted(choices, reverse = True):
            item = item_list[index - 1]
            is_valid, quantity_or_message = check_items_quantity("Enter the quantity of the item you want to remove from the cart: ", item, cart_data["cart_items"])
            if not is_valid:
                print(quantity_or_message)
                print("______________________________")
                continue
            
            decision = check_choice(f"remove {quantity_or_message} '{item}' from the cart? (yes/no): ", ["yes", "no"])
            if decision == "yes":
                unit_price = cart_data["cart_items"][item]["total_cost"] / cart_data["cart_items"][item]["quantity"]
                
                if item in cart_data["present_items"]:
                    cart_data["present_items"][item]["quantity"] += quantity_or_message
                else:
                    print(f"Item '{item}' has been removed from the store so quantity will not be updated.")
                
                cart_data["cart_items"][item]["quantity"] -= quantity_or_message
                cart_data["cart_items"][item]["total_cost"] -= (unit_price * quantity_or_message)
                
                print(f"item '{item}' with quantity {quantity_or_message} has been removed from the cart successfully.")
                print("______________________________")
                
                if cart_data["cart_items"][item]["quantity"] == 0:
                    del cart_data["cart_items"][item]
                    
                    # Item is gone from the cart at qty 0, so drop any discount keyed
                    # to its specific name (keep every discount that ISN'T that one).
                    cart_data["discount_list"] = [
                        discount for discount in cart_data["discount_list"]
                        if not(discount["type"] == "Specific item" and discount["item"] == item)
                    ]
                    
        if not cart_data["cart_items"]:
            print("Cart is empty now.")
            break

        choice = check_choice("Do you want to remove more items from the cart? (yes/no): ", ["yes", "no"])
        if choice != "yes":
            break
        
def view_menu():
    while True:
        print("_____________VIEW MENU_______________")
        print("1.Present Items\n2.Cart Items\n3.Remove Items\n4.Exit")
        print("________________________________")
        
        choice = check_int("Enter your choice(1-4): ", min = 1, max = 4)
        print()
        
        if choice == 1:
            if not cart_data["present_items"]:
                print("There are no items available in the shop.")
                print("______________________________")
                continue
            
            show_items(cart_data["present_items"], "AVAILABLE ITEMS")
            total_price = calculate_total(cart_data["present_items"])
            total_items = calculate_items(cart_data["present_items"])
            print(f"Overall Total Price : {total_price}\nTotal Items : {total_items}")
            
        elif choice == 2:
            if not cart_data["cart_items"]:
                print("There are no items in the cart.")
                print("______________________________")
                continue
            
            show_items(cart_data["cart_items"], "AVAILABLE ITEMS IN CART")
            total_price = calculate_total(cart_data["cart_items"])
            total_items = calculate_items(cart_data["cart_items"])
            print(f"Overall Total Price : {total_price}\nTotal Items : {total_items}")
            
        elif choice == 3:
            if not cart_data["removed_items"]:
                print("There are no removed items yet in the shop.")
                print("______________________________")
                continue
            
            show_items(cart_data["removed_items"], "REMOVED ITEMS")
            
        elif choice == 4:
            break

def calculate_total(dictionary):
    """
    Sum money across one dict. The same fn serves shop and cart, which store
    value differently (shop: quantity*price; cart: a running total_cost), so
    branching on the "total_cost" key tells us which convention the row uses.
    Side effect: also writes the running total into the matching cart_data slot
    so other code can read the latest total without re-walking the dict.
    """
    if not dictionary:
        print(f"{'Shop' if dictionary == cart_data['present_items'] else 'Cart'} is empty.")
        return
    total = 0
    for item in dictionary:
        if "total_cost" in dictionary[item]:
            total += dictionary[item]["total_cost"]
            cart_data['total_cost_cart'] = total
        else:
            total += dictionary[item]["quantity"] * dictionary[item]["price"]
            cart_data['total_cost_shop'] = total
    return total

def calculate_items(dictionary):
    if not dictionary:
        print(f"{'Shop' if dictionary == cart_data['present_items'] else 'Cart'} is empty.")
        return
    total_items = 0
    for item in dictionary:
        total_items += dictionary[item]["quantity"]
    return total_items

def calcualte_function():
    
    while True:
        print("_______________CALCULATE_______________")
        print("1. Calculate Total price in the cart\n2. Calculate total price in shop.\n3 Calculate total items in the cart.\n4. Calculate total items in the shop\n5. Exit.")
        print()
        choice = check_int("Enter your choice (1-5): ", min = 1, max = 5)
        print()
        
        if choice == 1:
            if not cart_data["cart_items"]:
                print("There are no items in the cart.")
                print("______________________________")
                continue
            print(f"Total price in the cart: {calculate_total(cart_data["cart_items"])}")
            
        elif choice == 2:
            if not cart_data["present_items"]:
                print("There are no items available in the shop.")
                print("______________________________")
                continue
            print(f"Total price in the shop: {calculate_total(cart_data['present_items'])}")
            
        elif choice == 3:
            if not cart_data["cart_items"]:
                print("There are no items in the cart.")
                print("______________________________")
                continue
            print(f"Total items in the cart: {calculate_items(cart_data["cart_items"])}")
        
        elif choice == 4:
            if not cart_data["present_items"]:
                print("There are no items available in the shop.")
                print("______________________________")
                continue
            print(f"Total items in the shop: {calculate_items(cart_data["present_items"])}")
        
        elif choice == 5:
            break

def discount_menu(dictionary):

    while True:
        print("_____________DISCOUNT_______________")
        print("1. Apply discount to a specific item.\n2. Apply discount to the total price.\n3. Exit.")

        choice = check_int("Enter your choice (1-3): ", min = 1, max = 3)
        print()

        if choice == 1:
            result = apply_discount_specific_item(dictionary)
            if result is not None:
                item, precent_discount, save = result
                cart_data["discount_list"].append({
                "type" : "Specific item",
                "item" : item,
                "percentage" : precent_discount,
                "saving" : save
            })
            show_discount()
            print("______________________________")

        elif choice == 2:
            result = apply_discount_total_price(dictionary)
            if result is not None:
                percent_discount, saved = result
                cart_data["discount_list"].append({
                    "type" : "Total price",
                    "percentage" : percent_discount,
                    "saving" : saved
                })
                show_discount()
                print("______________________________")

        elif choice == 3:
            break

def show_discount():
    if not cart_data["discount_list"]:
        print("There are no discounts yet.")
        print("______________________________")
        return
    for discount in cart_data["discount_list"]:
        if discount["type"] == "Specific item":
            print(f"The discount of {discount['percentage']}% has been applied to the item {discount['item']} you are saving {discount['saving']}.")
            
        elif discount["type"] == "All items":
            print(f"The discount of {discount['percentage']}% has been applied to all items you are saving {discount['saving']}.")
            
        elif discount["type"] == "Total price":
            print(f"The discount of {discount['percentage']}% has been applied to the total price you are saving {discount['saving']}.")
 
def apply_discount_total_price(dictionary):
    """
    Cut the whole basket by a percentage, split ACROSS items proportionally
    (each item loses a slice matching its share of the total). The
    `total_price == 0` guard stops a divide-by-zero when computing those
    proportional shares on an empty basket.
    """
    if not dictionary:
        print(f"There are no items in the {"cart" if dictionary == cart_data["cart_items"] else "shop"}.")
        print("______________________________")
        return
    
    discount = check_float("Enter the discount precentage: ", min = 0, max = 100)
    total_price = calculate_total(dictionary)
    
    if total_price == 0:
        print("The total price is 0, so there is nothing left to discount.")
        return
    
    saving_amount = (total_price * discount) / 100
    
    for item in dictionary:
        # Split the basket discount proportionally: each item loses its own
        # fraction (its value / total). The shares sum to 1, so the slices add
        # up to the saving exactly instead of dumping it all on one row.
        if "total_cost" in dictionary[item]:
            item_share = dictionary[item]["total_cost"] / total_price
            dictionary[item]["total_cost"] -= saving_amount * item_share
        elif "price" in dictionary[item]:
            item_share = dictionary[item]["price"] / total_price
            dictionary[item]["price"] -= saving_amount * item_share
            
    return discount, round(saving_amount, 2)

def apply_discount_specific_item(dictionary):
    """
    Discount one named item. The "total_cost"/"price" key branch auto-targets
    cart rows vs shop rows from the same function, and we return the saving so
    the caller records it in the discount list for the receipt.
    """
    if not dictionary:
        print(f"There are no items in the {"cart" if dictionary == cart_data["cart_items"] else "shop"}.")
        print("______________________________")
        return
    
    discount = check_float("Enter the discount precentage: ", min = 0, max = 100)
    
    while True:
        item = check_string("Enter the name of the item: ").capitalize()
        if item not in dictionary:
            print(f"Item '{item}' not found in the {"cart" if dictionary == cart_data["cart_items"] else "shop"}.")
            print("______________________________")
            continue
        break
    
    if "total_cost" in dictionary[item]:
        saved = (dictionary[item]["total_cost"]*discount) / 100
        dictionary[item]["total_cost"] -= saved
        
    elif "price" in dictionary[item]:
        saved = (dictionary[item]["price"]*discount) / 100
        dictionary[item]["price"] -= saved
        
    return item, discount, round(saved, 2)

def apply_discount_all_items(dictionary):
    """
    Apply the same percentage to every row and accumulate total savings
    (unit-price shop rows + total-cost cart rows). NOTE: not wired into
    discount_menu after the "All items" case was merged into "Total price".
    """
    if not dictionary:
        print(f"There are no items in the {"cart" if dictionary == cart_data["cart_items"] else "shop"}.")
        print("______________________________")
        return
    
    discount = check_float("Enter the discount precentage: ", min = 0, max = 100)
    total_saved = 0
    
    for item in dictionary:
        if "total_cost" in dictionary[item]:
            saved = (dictionary[item]["total_cost"]*discount) / 100
            dictionary[item]["total_cost"] -= saved
            total_saved += saved
        elif "price" in dictionary[item]:
            saved = (dictionary[item]["price"]*discount) / 100
            dictionary[item]["price"] -= saved
            total_saved += saved
            
    return discount, round(total_saved, 2)

def print_recipt():
    print("\n===============================================")
    print("                    RECIPT")
    print("===============================================")
    if not cart_data["cart_items"]:
        print("Cart is empty - no bill to print.")
        print("===============================================\n")
        return 
    
    bill = calculate_taxes_and_total()
    if bill is None:
        return
    
    if cart_data["discount_list"]:
        print("\n---DISCOUNTS APPLIED---")
        
        total_savings = 0
        
        for index, discount in enumerate(cart_data["discount_list"], start = 1):
            if discount["type"] == "Specific item":
                print(f"{index}, [Specific item] '{discount['item']}' {discount['percentage']}% off saved {discount['saving']}.")
            elif discount["type"] == "All items":
                print(f"{index}, [All items] {discount['percentage']}% off saved {discount['saving']}.")
            elif discount["type"] == "Total price":
                print(f"{index}, [Total price] {discount['percentage']}% off saved {discount['saving']}.")
                
            total_savings += discount["saving"]
        print(f"Total savings: {round(total_savings,2)}")
        
    if bill["gst_applied"] or bill["service_tax_applied"]:
        print("\n---TAXES APPLIED---")
        if bill["gst_applied"]:
            print("GST:")
            for item, info in bill["gst_breakdown"].items():
                print(f"'{item}' :Base price {info['base_price']} applied {info['gst_percent']}% -> +{info['gst_amount']} (with GST: {info['total_with_gst']})")
                
        if bill["service_tax_applied"]:
            print(f"Service Tax: {bill['service_tax_percent']}% -> +{bill['service_tax_amount']}.")
            
        print(f"Subtotal (after GST): {bill['subtotal']}.")
        
    print("\n---Items---")
    for index, item in enumerate(cart_data["cart_items"], start = 1):
        item_info = cart_data["cart_items"][item]
        line_total = bill["gst_breakdown"][item]["total_with_gst"]
        print(f"{index}, '{item}' - {item_info['quantity']} - Total: {line_total}.")
        
    print("-" * 50)
    print(f"GRAND TOTAL PAYABLE: {bill['grand_total']}.")
    print("===============================================\n")

def calculate_taxes_and_total():
    """
    Build the one bill dict print_recipt prints. Order matters: GST is per
    item on its base cost first, the subtotal is the sum of GST-inclusive item
    totals, and service tax goes on that subtotal (a tax layered on a taxed
    subtotal, the normal store convention). Every figure is returned so the
    receipt can show a clean breakdown, not just a final number.
    """
    if not cart_data["cart_items"]:
        print("There are no items in the cart to calculate taxes and total.")
        print("______________________________")
        return
    
    gst_breakdown = {}
    gst_apply = check_choice("Do you want to apply GST? (yes/no): ", ["yes", "no"]).lower()
    
    for item , info in cart_data["cart_items"].items():
        # base_price is the item's TOTAL in the basket (already qty*price, minus
        # any applied discount), so GST is computed on that whole figure, not per unit.
        base_price = info["total_cost"]
        if gst_apply == "yes":
            gst_percent = check_float(f"Enter the GST for {item} (base price-{base_price}) (1-100): ", min = 0, max = 100)
            gst_amount = (base_price * gst_percent) / 100
        else:
            gst_percent, gst_amount = 0.0, 0.0
        
        total_with_gst = base_price + gst_amount
        gst_breakdown[item] = {
            "base_price" : base_price,
            "gst_percent" : gst_percent,
            "gst_amount" : gst_amount,
            "total_with_gst" : round(total_with_gst, 2)
            }
        
    subtotal = round(sum(v["total_with_gst"] for v in gst_breakdown.values()), 2)
    
    apply_service_text = check_choice(f"Do you want to apply service tax on the subtotal ({subtotal})? (yes/no): ", ["yes", "no"]).lower()
    
    if apply_service_text == "yes":
        service_tax_percent = check_float("Enter the service tax percentage: ", min = 0, max = 100)
        service_tax_amount = round((subtotal * service_tax_percent) / 100, 2)
    else:
        service_tax_percent, service_tax_amount = 0.0, 0.0
        
    grand_total = round(subtotal + service_tax_amount, 2)
    
    return {
        "gst_breakdown" : gst_breakdown,
        "gst_applied" : gst_apply == "yes",
        "subtotal" : subtotal,
        "service_tax_percent" : service_tax_percent,
        "service_tax_amount" : service_tax_amount,
        "service_tax_applied" : apply_service_text == "yes",
        "grand_total" : grand_total
        }

def menu():
    while True:
        print("_____________MENU_______________")
        print("1. ADD MENU\n2. REMOVE MENU\n3. RESOTCK MENU\n4. VIEW MENU\n5. CALCULATE TOTAL\n6. APPLY DISCOUNT\n7. PRINT BILL\n8. EXIT")
        print("________________________________")
    
        choice = check_int("Enter your choice (1-8): ", min = 1, max = 8)
        print()
        
        if choice == 1:
            add_menu()
        elif choice == 2:
            remove_menu()
        elif choice == 3:
            restock_menu()
        elif choice == 4:
            view_menu()
        elif choice == 5:
            calcualte_function()
        elif choice == 6:
            discount_menu(cart_data["cart_items"])
        elif choice == 7:
            print_recipt()
        elif choice == 8:
            break

def add_menu():
    while True:
        print("_____________ADD MENU_______________")
        print("1. Add item to the cart.\n2. Add item to the shop.\n3. Exit.")
        
        choice = check_int("Enter your choice (1-3): ", min = 1, max = 3)
        print()
        
        if choice == 1:
            add_items_in_cart()
        elif choice == 2:
            add_items_in_shop()
        elif choice == 3:
            break
     
def remove_menu():
    while True:
        print("_____________REMOVE MENU_______________")
        print("1. Remove item from the cart.\n2. Remove item from the shop.\n3. Exit.")
        
        choice = check_int("Enter your choice (1-3): ", min = 1, max = 3)
        print()
        
        if choice == 1:
            remove_items_from_cart()
        elif choice == 2:
            add_the_operation("remove", cart_data["present_items"], cart_data["removed_items"])
        elif choice == 3:
            break
        
def main():
    menu()
    
if __name__ == "__main__":
    main()