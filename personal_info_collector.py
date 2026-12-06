from datetime import datetime
print("Enter you name, and, and height")
name, age, height = input("name "), int(input("age ")), float(input("height "))
current_year = datetime.now().year
print(f"Your name is {name.upper()}, {name.title()}, {name.lower()}, you are {age}, and your height is {height}cm")
print(f"You were born in {current_year - int(age)}")
