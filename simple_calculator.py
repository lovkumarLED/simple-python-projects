import math

def checking_string(value): # to check a sting value and convert it to int or float if possible, otherwise return the string value
    try:
        int(value)
        return int(value)
    except ValueError:
        try:
            num=float(value)
            return num
        except ValueError:
            return value


def find_datatype(value): # to find the datatype of a value
    if type(value) == int: # we can also use isinstance(value,int) to check if the value is int,float or str 
        return "integer"
    elif isinstance(value, float):# isinstance is good for inheritance and high level programing
        return "float"
    elif isinstance(value, str):
        return "string"
    
def operation_choice(operation, x, y): # function to perform calculation based on the operation choice of the user
    while operation not in [1,2,3,4,5,6,7]:
        print("Invalid operation, please enter a valid operation")
        operation = int(input("enter the number corresponding to the operation you want to perform: "))
    else:
        try:
            if operation == 1:
                print(f"The resulat of {x} + {y} is : ", x+y)
            elif operation == 2:
                print(f"The resulat of {x} - {y} is : ", x-y)
            elif operation == 3:
                print(f"The resulat of {x} * {y} is : ", x*y)
            elif operation == 4:
                print(f"The resulat of {x} / {y} is : ", x/y)
            elif operation == 5:
                print(f"The resulat of {x} power {y} is : {pow(x,y)}")
            elif operation == 6:
                print(f"The square root of {x} is : {math.sqrt(x)}")
                print(f"The square root of {y} is : {math.sqrt(y)}")
            elif operation == 7:
                print(f"The absolute value of {x} is : {abs(x)}")
                print(f"The absolute value of {y} is : {abs(y)}")
            else:
                print("Invalid operation")
        except ZeroDivisionError:
            print("you cannot divide by zero, don't be a fool get some common sense")
        except ValueError:
            print("you cannot perform square root of a negative number :(")
    
try:
    while(True):
        A, B = (input("Enter the first number: ")), (input("Enter the second number to calculate: "))
        x,y = checking_string(A), checking_string(B)
        if type(x) == str or type(y) == str:
            print("you have entered a string, please enter a valid number to perform the calculation")
            continue
        else:
            break
    print("The datatype of the fist number is : ",find_datatype(x))
    print("The datatype of the second number is : ",find_datatype(y))
    print(f"what operation do you want to perform on {A} and {B}?")# i should put try after this line because i should use it only for risky user input
    print("1. Addition\n2. subtraction\n3. multiplication\n4. division\n5. power\n6. square root\n7. find absolute value")
    operation = int(input("enter the number corresponding to the operation you want to perform: "))
    operation_choice(operation, x, y)
except ValueError:
    print("to apply the calculator, please enter a valid number")