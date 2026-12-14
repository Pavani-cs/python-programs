Season = 2
match Season:
    case 1:
        print("Summer season")
    case 2:
        print("Rainy season")
    case 3:
        print("Winter season")
    case 4:
        print("Spring season")
    
# Default value              Use _(underscore)character as the last case value that execute when there are not other matches
day = 1
match day:
    case 2:
        print("today is tuesday")
    case 3:
        print("today is wednesday")
    case _:
        print("weekend")

# combine values          use | (or) operator in case value to check for more than one value in one case
month = 3
match month:
    case 1|2|3|4|5|6|7|8|9:
        print("the value in between 1 - 9")
    case 10|11|12:
        print("the value in between 10 - 12 ")

# Examples
month = 5
day =4
match day:
    case 1|2|3|4|5 if month == 4:
        print("A weekday in April")
    case 1|2|3|4|5 if month == 5:
        print("A weekday is May")
    case _:
        print("No match")

# Traffic signal
colour = input("Enter traffic colour:")
match colour.lower():
    case "red":
        print("Red: stop")
    case "yellow":
        print("Be ready")
    case "green":
        print("Go")
    case _:
        print("Invalid colour")    

Character = input("Enter character:")
match Character.lower():
    case "a"|"e"|"i"|"o"|"u":
        print("Vowel")
    case _:
        print("consonent")

character = input("Enter character:")
match character.lower():
    case "a"|"e"|"i"|"o"|"u":
        print("Vowel")
    case _:
        if len(character) > 1:
            print("Please enter only one character")
        else:
            print("Consonent")

# ATM Menu
balance = 5000
print("1. Check Balance")
print("2. Deposit")
print("3. Withdraw")
print("4. Exit")
choice = int(input("enter choice:"))
match choice:
    case 1:
        print("Available balance:",balance)
    case 2:
        amount = int(input("enter deposit amount:"))
        balance += amount
        print("Deposit sucessful")
        print("Updated Balance")
    case 3:
        amount = int(input('enter withdrawal amount:'))
        if amount <= balance:
            balance -= amount
            print("Withdrawal sucessful")
            print("Remaining balance:",balance)
        else:
            print("Insufficient balance")
    case 4:
        print("Thank you for using ATM")
    case _:
        print("Invalid choice")

# Food ordering system
print("1. Pizza - 200")
print("2. burger - 100")
print("3. Biryani - 150")
print("4. Sandwich - 80")
choice = input("Select your food:")
match choice.lower():
    case "pizza":
        print("Selected Pizza \n Price: 200")
    case "burger":
        print("selected Burger \n Price: 100")
    case "biryani":
        print("selected Biryani \n Price: 150")
    case "sandwich":
        print("selected Sandwich \n Price: 80")
    case _:
        print("Invalid Food choice")

# Employee salary system
employee_type = input("Enter Employee type:")
match employee_type.upper():
    case "PERMANENT":
        print("salary : 30,000")
    case "CONTRACT":
        print("salary : 20,000")
    case "INTERN":
        print("salary : 10,000")
    case _:
        print("Invalid employee type")

# Nested match
country = input("enter country:")
match country.upper():
    case "INDIA":
        city = int(input("enter city:"))
        match city:
            case 1:
                print("city: Hyderabad")
            case 2:
                print("city: Mumbai")
            case 3:
                print("city: Dehil")
            case _:
                print("city: invalid city")
    case "USA":
        city =int(input("enter city:"))
        match city:
            case 1:
                print("city: new york")
            case 2:
                print("city: california")
            case _:
                print("invalid city")
    case _:
        print("invalid country")

day = int(input("enter day(1-7):"))
month = input("enter month: ")
match day:
    case 1|2|3|4|5 if month.lower() == "april":
        print("weekday in april")
    case 1|2|3|4|5 if month.lower() == "may":
        print("weekday in may")
    case _:
        print("no match")



       
    
    








