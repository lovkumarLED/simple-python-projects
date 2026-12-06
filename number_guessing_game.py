import random
from decimal import Decimal

def check_input(): # to check user input
    value = input().strip()
    try:
        int(value)
        return int(value)
    except ValueError:
        try:
            float(value)
            return float(value)
        except ValueError:
            try:
                str(value)
                return str(value)
            except ValueError:
                return value

def check_choices(): # to check user input but only in str yes or no
    while True:
        print("enter your choice: ",end="")
        choice = check_input()
       
        if choice in ['yes', 'no']:
            return choice
        elif isinstance(choice, (int,float)) or isinstance(choice, Decimal):
            print("Invalid input. Please enter 'yes' or 'no', not numbers.")
            continue
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")
            continue
    

def computer_guess(): # to generate random number
    return random.randint(-100, 100)
    

def user_guess(): # to get user guess and also check if it is valid
    while True:
        print("enter your guess (-100 to 100): ",end="")
        guess = check_input()
        
        if isinstance(guess, int):
            if guess < -100 or guess > 100:
                print("Invalid input. Please enter a number between -100 and 100.")
                continue
            else:
                return guess
        elif isinstance(guess, float) or isinstance(guess, Decimal) or isinstance(guess, str):
            print("Invalid input. Please enter a whole number.")
            continue
        else:
            print("Invalid input. Please enter a number.")
            continue
        
def display_menu(): # this function prevent the dev to use the same line in many functions
    print()
    print(".__________CONFIRMATION MENU__________.")
    print("Do you want a hint about the number? (yes/no)\nBut if you do that you will lose one hint.",end="")
    return check_choices()
            
def odd_or_even(number): # to check if the number is odd or even
    if number % 2 == 0:
        return "even"
    else:
        return "odd"
    
def positive_or_negative(number): # to check if the number is positive or negative
    if number > 0:
        return True
    elif number < 0:
        return False
    elif number == 0:
        return "zero"
    
def last_digit(number):             # def last_digit(number): (to get the last digit of a number)
    return abs(number) % 10         #   num_str = str(abs(number))
                                    #   return int(num_str[-1])
def first_digit(number):         # def first_digit(number): (to get the first digit of a number)
    number = abs(number)         #      num_str = str(abs(number))
    while number >=10:           #      return int(num_str[0])
        number = number // 10
    return number
# % modular operator give us the remainder of the division of two numbers
# but // floor division operator give us the quotient of the division and drop the remainder

def hint1( number,hints):  # show the user if the number is odd or even (all the hint are devided into different functions blocks for better structure)
    choice = display_menu()
    if choice == 'yes':
        hints -= 1
        print()
        print("._______________your_hint_______________.")
        print(f"The number is {odd_or_even(number)}. remainig hints: {hints}")
    elif choice == 'no':
        print()
        print("_____________no hint______________")
        print(f"You chose not to receive a hint about odd or even. remainig hints: {hints}")
    return hints
    
def hint2( number, hints): # show the user the range of the number
    choice = display_menu()
    if choice == 'yes':
        print()
        print("._______________your_hint_______________.")
        hints -= 1
        if (number >=0 and number <= 25) or (number < 0 and number >= -25):
            print(f"The number is between 0 and 25 or 0 and -25. remainig hints: {hints}")
        elif (number > 25 and number <= 50) or (number < -25 and number >= -50):
            print(f"The number is between 25 and 50 or -25 and -50.remainig hints: {hints}")
        elif (number > 50 and number <= 75) or (number < -50 and number >= -75):
            print(f"The number is between 50 and 75 or -50 and -75.remainig hints: {hints}")
        elif (number > 75 and number <= 100) or (number < -75 and number >= -100):
            print(f"The number is between 75 and 100 or -75 and -100.remainig hints: {hints}")
    elif choice == 'no':
        print()
        print("_____________no hint______________")
        print(f"You chose not to receive a hint about the range of the number. remainig hints: {hints}")
    return hints
    
    
def hint3( number, hints): # show the user if the number is positive or negative
    choice = display_menu()
    if choice == 'yes':
        print()
        print("._______________your_hint_______________.")
        hints -= 1
        if positive_or_negative(number) == True:
            print(f"The number is positive. remainig hints: {hints}")
        elif positive_or_negative(number) == False:
            print(f"The number is negative. remainig hints: {hints}")
        elif positive_or_negative(number) == "zero":
            print(f"The number is zero. congratulations! you won the gmme by luck. remainig hints: {hints}")
            exit()
    elif choice == 'no':
        print()
        print("_____________no hint______________")
        print(f"You chose not to receive a hint about the range of the number. remainig hints: {hints}")
    return hints

def hint4( number, hints): # show the user the last digit of the number or the first digit
    choice = display_menu()
    if choice == 'yes':
        print()
        print("._______________your_hint_______________.")
        hints -= 1
        print("Enter 1 to get the last digit of the number or 2 to get the first digit of the number.",end="")
        while True:
            print("enter your decision: ",end="")
            decision = check_input()
            if decision == 1:
                print(f"The last digit of the number is {last_digit(number)}. remainig hints: {hints}")
                break
            elif decision == 2:
                print(f"The first digit of the number is {first_digit(number)}. remainig hints: {hints}")
                break
            elif isinstance(input, float) or isinstance(input, Decimal) or isinstance(input, str):
                print("Invalid input. Please enter a whole number.")
                continue
            elif input <= 0 or input > 2:
                print("Invalid input. Please enter a number between 1 and 2.")
                continue
            else:
                print("Invalid input. Please enter a number.")
                continue
    elif choice == 'no':
        print()
        print("_____________no hint______________")
        print(f"You chose not to receive a hint about the last digit of the number. remainig hints: {hints}")
    return hints

    
def menu_navigation(number,hints): # this function help the user to navigate the menu of hints with valid input and return the number of available hints
    print()
    print("<................HINTS MENU..............>")
    print("                                          ")
    print("1.get if the number is odd or even.\n2 get the range of the number.\n3.get if the number is positive or negative.\n4.get the last digit of the number or get the first digit of the number.\n5.view the number of available hints left also exit the menu.\n6.exit the game.")
    while True:
        print("SELECT YOUR OPTION: ",end="")
        choice = check_input()
        if choice in [1,2,3,4,5,6]:
            if choice == 1:
                hints = hint1(number,hints)
                return hints
            elif choice == 2:
                hints = hint2(number,hints)
                return hints
            elif choice == 3:
                hints = hint3(number,hints)
                return hints
            elif choice == 4:
                hints = hint4(number,hints)
                return hints
            elif choice == 5:
                print(f"You chose not to receive a hint. remainig hints: {hints}")
                return hints
            elif choice == 6:
                print("Thanks for playing!")
                exit()
        elif isinstance(choice, float) or isinstance(choice, Decimal) or isinstance(choice, str):
            print("Invalid input. Please enter a whole number.")
            continue
        elif(choice <= 0 or choice > 4):
            print("Invalid input. Please enter a number between 1 and 6.")
            continue
        else:
            print("Invalid input. Please enter a number.")
            continue


def check_prediction(number): # to check if the user guessed the number and also show the number of chances left as well as repete the hints for each guess
    chances = 3
    hints =3
    print()
    while chances != 0:
        while hints != 0:
            hints = menu_navigation(number,hints)
            if hints == 0:
                print("YOU HAVE RUN OUT OF HINTS :(")
                break
            elif hints > 0:
                print()
                print("+_______________NEW_HINT_______________+")
                print("do you want more hints? (yes/no)")
                choice = check_choices()
                if choice == 'yes':
                    pass
                elif choice == 'no':
                    break
        print()
        guess = user_guess()
        chances -= 1
        if guess == number:
            print("You guessed the number!, Tnk you for playing!")
            exit()
        elif guess > number:
            print("Your guess is too high. Try again.")
            print(f"You have {chances} chances left.")
            continue
        elif guess < number:
            print("Your guess is too low. Try again.")
            print(f"You have {chances} chances left.")
            continue
    

def main(): # main function
    print("._____________START GAME_______________.")
    print()
    print("Welcome to the Number Guessing Game!")
    number = computer_guess()
    print("I have selected a number between -100 and 100. Can you guess it?")
    print("you have Three hints to guess the number.")
    check_prediction(number)
    print(f"The number was {number}. Thanks for playing!")
    
if __name__ == "__main__":
    main()