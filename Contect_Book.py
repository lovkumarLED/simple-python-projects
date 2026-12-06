List_of_contects = []
deleted_contects = []
Block_List = []
Fav_list = []

def clean_input(prompt):
    return input(prompt).strip()

def check_int(prompt, min = None, max = None ):
    while True:
        try:
            number = int(input(prompt))
            if (min is not None and  number >= min) and (min is not None and number <= max):
                return number
            else:
                print(f"Invalid input. Please enter a number between {min} and {max}.")
                print("______________________________")
                continue
        except ValueError:
            print(f"Invalid input. Please enter valid numbers not strings.")
            print("______________________________")
        
def check_string(prompt):
    while True:
        string = clean_input(prompt)
        if string.replace(" ","").isalpha() and string != "":
            return string
        else:
            print("Invalid input. Please enter a valid string.")
            print("______________________________")
  
def check_choice(prompt, choices):
    while True:
        choice = clean_input(prompt)
        if choice in choices:
            return choice
        else:
            print(f"Invalid input. Please enter one of the following: {', '.join(choices)}.")
            print("______________________________")

def check_email():
    while True:
        email = clean_input("Enter the email: ")
        if " " not in email and email.count("@") == 1:
            if email.endswith("@gmail.com"):
                username, domain = email.split("@")
                if len(username) > 0:
                    return email
        print("Invalid input. Please enter a valid email.")
        print("______________________________")
        
def check_phone_number():
    while True:
        phone_number = clean_input("Enter the phone number which are valid in india [numbers starts with 6,7,8,9]: ")
        if phone_number.isdigit() and len(phone_number) == 10:
            if len(set(phone_number)) > 1:
                if phone_number[0] in ["6", "7", "8", "9"]:
                    return phone_number
        print("Invalid input. Please enter a valid phone number.")
        print("______________________________")

def check_contact_number(data):
    if len(List_of_contects) == 0:
        return None
    if len(List_of_contects) != 0:
        for contacts in List_of_contects:
            if contacts["Phone Number"] == data:
                print("phone number already exist enter a new one.")
                print("______________________________")
                return 1
        return None
    
def enter_phone_number():
    while True:
        phone_number = check_phone_number()
        if check_contact_number(phone_number) is None:
            return phone_number
        else:
            continue
        

def check_contact_email(data):
    if len(List_of_contects) == 0:
        return None
    if len(List_of_contects) != 0:
        for contacts in List_of_contects:
            if contacts["Email"] == data:
                print("Email already exist enter a new one.")
                print("______________________________")
                return 1
        return None

def enter_email():
    while True:
        email = check_email()
        if check_contact_email(email) is None:
            return email
        else:
            continue

def check_category(prompt, options):
    while True:
        category = clean_input(prompt).capitalize()
        if category in options:
            return category
        else:
            print("Invalid input. Please enter a valid category.")
            print("______________________________")

def add_contects():
    while True:
        value = check_int("How many contects you want to add, only up to 10: ", min = 1, max = 10)
        for i in range(value):
            
            print("_________ADD_CONTECTS_________")
            category = check_category("options:[Family, Friend, Relative, Work]\nEnter the category: ", ["Family", "Friend", "Relative", "Work",])
            name = check_string("Enter the name: ").capitalize()
            phone_number = enter_phone_number()
            email = enter_email()
            contects = {"Category": category,"Name": name, "Phone Number": phone_number, "Email": email}
            List_of_contects.append(contects)
            print("Contects added successfully.")
            print("______________________________")
            
        choice = check_choice("Do you want to add more contects? (yes/no): ", ["yes", "no"]).lower()
        if choice == "yes":
            continue
        else:
            return

def view_contects(get_list,titel):
    if len(get_list) == 0:
        print("No contects found.")
        print("______________________________")
        return None
    
    print(f"___________________{titel}___________________")
    for index,contects in enumerate(get_list, start=1):
        print(f"--------------{index}.{contects['Category']}--------------")
        print(f"Name: {contects["Name"]}")
        print(f"Phone Number: {contects["Phone Number"]}")
        print(f"Email: {contects["Email"]}")
        print()
    print("______________________________________________")
    
def view_list():
    while True:
        print("_______VIEW_CONTECTS_______")
        print("1. All Contects")
        print("2. view infor mation of particular contects")
        print("3. Block List")
        print("4. Fav List")
        print("5. Delete Contects")
        print("6. Exit")
        print("______________________________")
        choice = check_int("Enter your choice: ", min = 1, max = 6)
        if choice == 1:
            view_contects(List_of_contects,"All Contects")
        elif choice == 2:
            view_numbers_of_contects()
        elif choice == 3:
            view_contects(Block_List,"Block List")
        elif choice == 4:
            view_contects(Fav_list,"Fav List")
        elif choice == 5:
            view_contects(deleted_contects,"Delete Contects")
        elif choice == 6:
            return
    
def search_name():
    while True:
        found_name = []
        name = check_string("Enter the name: ").capitalize()

        for contects in List_of_contects:
            if contects["Name"] == name:
                found_name.append(contects)

        if found_name:
            print("_____________name_found_____________")
            for index,contects in enumerate(found_name, start=1):
                print(f"{index}. {contects['Category']}")
                print(f"Name: {contects['Name']}")
            print("______________________________")
        else:
            print(f"No contects related to this {name} found.")
            print("______________________________")
            return

        while True:
            choice = check_int("whoes information do you want to view? ",min = 1, max = len(found_name))
            if choice > 0 and choice <= len(found_name):
                print(f"Name : {found_name[choice-1]['Name']}")
                print(f"Phone Number : {found_name[choice-1]['Phone Number']}")
                print(f"Email : {found_name[choice-1]['Email']}")
                print("______________________________")
                print()
                disition = check_choice("Do you want to view another contect? (yes/no): ", ["yes", "no"]).lower()
                if disition == "yes":
                    continue
                else:
                    return
                
def search_phone_number():
    while True:
        found_number =[]
        phone_number = check_phone_number()
        
        for contects in List_of_contects:
            if contects["Phone Number"] == phone_number:
                found_number.append(contects)

        if found_number:
            print(f"____________{found_number[0]['Category']}_____________")
            print(f"Name: {found_number[0]['Name']}")
            print(f"Phone Number: {found_number[0]['Phone Number']}")  
            print(f"Email: {found_number[0]['Email']}")
            print("______________________________")
            return 
        else:
            print(f"No contects related to this {phone_number} found.")
            print("______________________________")
            continue
            
def search_email():
    while True:
        found_email =[]
        email = check_email()
        
        for contects in List_of_contects:
            if contects["Email"] == email:
                found_email.append(contects)

        if found_email:
            print(f"____________{found_email[0]['Category']}_____________")
            print(f"Name: {found_email[0]['Name']}")
            print(f"Phone Number: {found_email[0]['Phone Number']}")  
            print(f"Email: {found_email[0]['Email']}")
            print("______________________________")
            return 
        else:
            print(f"No contects related to this {email} found.")
            print("______________________________")
            continue

def search_a_particular_contect():
    while True:
        if List_of_contects == []:
            print("No contects found.")
            print("______________________________")
            return
        print("_________Search_Contect_________")
        print("1. search by name")
        print("2. search by phone number")
        print("3. search by email")
        print("4. Go Back")
        choice = check_int("Enter your choice(1-4): ", min=1, max=4)
        print()
        if choice == 1:
            search_name()
        elif choice == 2:
            search_phone_number()
        elif choice == 3:
            search_email()
        elif choice == 4:
            return
        
def view_numbers_of_contects():
    for index, numbers in enumerate(List_of_contects, start=1):
            print(f"{index}. {numbers['Name']} {numbers['Phone Number']}")
    while True:
        choice = check_int("Enter the index of the number which information you want to view: ",min=1, max=len(List_of_contects))
        if choice > 0 and choice <= len(List_of_contects):
            print(f"____________{List_of_contects[choice-1]['Category']}_____________")
            print(f"Name: {List_of_contects[choice-1]['Name']}")
            print(f"Phone Number: {List_of_contects[choice-1]['Phone Number']}")
            print(f"Email: {List_of_contects[choice-1]['Email']}")
            print("______________________________")
        
        else:
            print("Invalid input. Please enter a number within the range of 1 to", len(List_of_contects))
            print("______________________________")
            continue
            
        disition = check_choice("Do you want to view another contect? (yes/no): ", ["yes", "no"]).lower()
        if disition == "yes":
            continue
        else:
            return
        
def view_list_of_contects():
    for index, number in enumerate(List_of_contects, start=1):
        print(f"{index}. {number['Name']} {number['Phone Number']}")
        
def multiple_choices(prompt, get_list):
    while True:
        string = clean_input(prompt)
        
        choices_split = string.split()
            
        if choices_split and all(num.isdigit() for num in choices_split):
            chosen_indices = set(int(num) for num in choices_split)
                
            is_valid = True
            
            for number in chosen_indices:
                if number > len(get_list) or number <= 0:
                    print("There is an invaled index in your input. Enter it again with valid index")
                    print("______________________________")
                    is_valid = False
                    break
                    
            if not is_valid:
                continue
                
            return chosen_indices
            
        else:
            print("Invalid input. Please enter numbers separated by spaces.")
            print("______________________________")
            continue
        
def add_to_operation(prompt,get_list,get_list_2):
    while True:
        if get_list == []:
            print("No contects found.")
            print("______________________________")
            return
        
        print(f"__________________{prompt}___________________")
        for index, numbers in enumerate(get_list, start=1):
            print(f"{index}. {numbers['Name']} {numbers['Phone Number']}")
                
        choices = multiple_choices(f"Enter the the index of the number which you want to add in {prompt}\nplease enter numbers within the ranbe of 1 to {len(get_list)}: ",get_list)
        print()
        
        unique_indences = sorted([i-1 for i in choices], reverse=True)
        # change the index to int making them real index shorting it and reversing it
        for index in unique_indences:
            if 0 <= index < len(get_list):
                get_list_2.append(get_list.pop(index))
            
        print(f"Contects added to {prompt} successfully.")
        print("______________________________")
            
        if get_list:
            desition = check_choice(f"Do you want to add more contects in {prompt}? (yes/no): ", ["yes", "no"]).lower()
            print()
            if desition == "yes":
                continue
            else:
                return
        else:
            print("There are no more contects to add in favrite list.")
            return
                
def delete_all():
    while True:
        desition = check_choice("Do you want to delete all contects? (yes/no): ", ["yes", "no"]).lower()
        if desition == "yes":
            for contects in List_of_contects:
                if deleted_contects == [] or contects not in deleted_contects:
                    deleted_contects.append(contects)
            #deleted_contects.extend(List_of_contects) # delete_contects = List_of_contects.copy() (it will add all the items to the deleted list.)
            List_of_contects.clear()
            print("All contects deleted successfully.")
            print("______________________________")
            return
        else:
            print("Contects not deleted.")
            print("______________________________")
            return

def delete_menu():
    while True:
        if List_of_contects == []:
            print("No contects found.")
            print("______________________________")
            return
        print("_________Delete_Contect_________")
        print("1. Delete Specific Contect")
        print("2. Delete All Contects")
        print("3. Go Back")
        choice = check_int("Enter your choice(1-3): ", min=1, max=3)
        print()
        if choice == 1:
            add_to_operation("Contects",List_of_contects,deleted_contects)
            break
        elif choice == 2:
            delete_all()
            break
        elif choice == 3:
            return
    return

def update_category(choice):
    while True:
        new_category = check_string("Enter the new category:[Family, Friend, Relative, Work]  ").capitalize()
        if List_of_contects[choice-1]['Category'] == new_category:
            print("you have entered the same category as before.")
            print("______________________________")
            return None
        else:
            List_of_contects[choice-1]["Category"] = new_category
            print("Category updated successfully.")
            print("______________________________")
            return 1

def update_name(choice):
    while True:
        new_name = check_string("Enter the new name: ").capitalize()
        if List_of_contects[choice-1]['Name'] == new_name:
            print("You have entered the same name as before.")
            print("______________________________")
            return None
        else:
            List_of_contects[choice-1]["Name"] = new_name
            print("Name updated successfully.")
            print("______________________________")
            return 1

def update_phone_number(choice):
    while True:
        new_number = check_phone_number()
        if List_of_contects[choice-1]['Phone Number'] == new_number:
            print("You have entered the same phone number as before")
            print("______________________________")
            return None
        
        if check_contact_number(new_number) is not None:
            continue
        
        else:
            List_of_contects[choice-1]["Phone Number"] = new_number
            print("Phone Number updated successfully.")
            print("______________________________")
            return 1
        
def update_email(choice):
    while True:
        new_email = check_email()
        if List_of_contects[choice-1]['Email'] == new_email:
            print("You have entered the same email as before")
            print("______________________________")
            return None
        
        if check_contact_email(new_email) is not None:
            continue
        
        else:
            List_of_contects[choice-1]["Email"] = new_email
            print("Email updated successfully.")
            print("______________________________")
            return 1

def update_a_contect():
    while True:
        if List_of_contects == []:
            print("No contects found.")
            print("______________________________")
            return
        print("_________Update_Contect_________")
        view_list_of_contects()
        choice = check_int("Enter the index of the number which information you want to update: ", min=1, max=len(List_of_contects))
        while True:
            print()
            if choice > 0 and choice <= len(List_of_contects):
                print(f"____What_do_you_want_to_update_in_{List_of_contects[choice-1]["Name"]}____")
                print("1. Update Category")
                print("2. Update Name")
                print("3. Update Phone Number")
                print("4. Update Email")
                print("5. Go Back")
                desition = check_int("Enter your choice(1-4): ", min=1, max=5)
                print()
                
                if desition == 1:
                    value = update_category(choice)
                    if value is None:
                        continue

                elif desition == 2:
                    value = update_name(choice)
                    if value is None:
                        continue

                elif desition == 3:
                    value = update_phone_number(choice)
                    if value is None:
                        continue

                elif desition == 4:
                    value = update_email(choice)
                    if value is None:
                        continue

                elif desition == 5:
                    return
            choice2 = check_choice("Do you want to update more ? (yes/no): ", ["yes", "no"]).lower()
            if choice2 == "yes":
                continue
            else:
                return
            
def block_unblock():
    while True:
        print("_________Block_Unblock_________")
        print("1. Block List ")
        print("2. Unblock List")
        print("3. Go Back")
        choice = check_int("Enter your choice(1-3): ", min=1, max=3)
        print()
        if choice == 1:
            add_to_operation("Contects",List_of_contects,Block_List)
        elif choice == 2:
            add_to_operation("Block List",Block_List,List_of_contects)
        elif choice == 3:
            return
        else:
            print("Invalid input. Please enter a valid number.")
            print()
            continue

def fav_unfav():
    while True:
        print("_________Favrite_Unfavorite_________")
        print("1. Fav List ")
        print("2. UnFav List")
        print("3. Go Back")
        choice = check_int("Enter your choice(1-3): ", min=1, max=3)
        print()
        if choice == 1:
            add_to_operation("Contects",List_of_contects,Fav_list)
        elif choice == 2:
            add_to_operation("Favrite Contects",Fav_list,List_of_contects)
        elif choice == 3:
            return
        else:
            print("Invalid input. Please enter a valid number.")
            print()
            continue

def main():
    menu()
    choice = check_int("Enter your choice: ", min=1, max=8)
    print()
    while True:
        if choice in list(range(1,9)):
            if choice == 1:
                add_contects()
            elif choice == 2:
                view_list()
            elif choice == 3:
                search_a_particular_contect()
            elif choice == 4:
                delete_menu()
            elif choice == 5:
                update_a_contect()
            elif choice == 6:
                block_unblock()
            elif choice == 7:
                fav_unfav()
            elif choice == 8:
                exit()
            menu()
            choice = check_int("Enter your choice: ", min=1, max=8)
            print()
        else:
            print("Invalid input. Please enter a valid number.")
            print()
            menu()
            choice = check_int("Enter your choice: ", min=1, max=8)
            print()

def menu():
    print("_______________Contect_Book_______________")
    print("1. Add Contects")
    print("2. View Contects")
    print("3. search a particular Contect")
    print("4. Delete a Contect")
    print("5. update a Contect")
    print("6. Add a contect to Block List")
    print("7. Add a contect to favourites list")
    print("8. Exit")
    
if __name__ == "__main__":
    main()