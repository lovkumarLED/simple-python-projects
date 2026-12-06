
while True:
    try:
        age = int(input("Enter your age: "))
    except ValueError:
        print("Please enter a valid age.")
        continue
    else:
        if age > 0 and age < 16:
            print("you are a minor")
        elif age >= 16 and age < 18:
            print("you are a teenager you can drive but can't vote")
        elif age >= 18 and age < 25:
            print("you are an adult you can vote, drive but can't rent a car")
        elif age >=25 and age < 55:
            print("you are a mature adult now you can do vote, drive, rent a car and many things")
        elif age >=55 and age <= 65:
            print("you are a senior citizen you can retire and get pensions")
        elif age > 65 and age <= 120:
            print("you are old now just enjoy you life ")
        if (age is None) or (age <= 0) or (age > 120):
            print("stop playing with number and put your age.")
            continue
        break