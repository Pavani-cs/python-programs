a = 10
b = 5
if a > b:
    print("a is greater than b")

number = 1000
if number > 0:
    print("number is positive")

# Multiple statements in if block
    age = 18
    if age >= 18:
        print("You are an adult")
        print("You can vote")
        print("You have full legal rights")

is_logged_in = True
if is_logged_in:
    print("Welcome back!")

# Even number
num = 8
if num % 2 == 0:
    print("Number is even")

# odd number
num = int(input("Enter number:"))
if num % 2 != 0:
    print("The number is odd")

# check number is greater than 10
num = int(input("enter number:"))
if num > 10:
    print("The number is greater than 10")

# Students marks
students_marks = int(input("enter marks: "))
if students_marks >= 40:
    print("passed")

# Divisible by 5
num = 15
if num % 5 == 0:
    print("the number is divisible by 5")

char = input("Enter character:")
if char == "A":
    print("The character is A")

# check two numbers are equal
num1 = int(input("enter num1:"))
num2 = int(input("enter num2:"))
if num1 == num2:
    print("Both are equal")

num = 2
if num > 0 and num % 2 == 0:
    print("The number is positive and even")

age = int(input("Enter age:"))
if age >= 18 and age <= 60:
    print("Age is between 18 and 60")

num = 15
if num % 3 == 0 and num % 5 == 0:
    print("It divisible by both 3 and 5")

username = input("Enter username: ")
if username == "admin":
    print("Welcome admin")

password = input("Enter password:")
if password == "1234":
    print("correct password")

num = int(input("enter num:"))
if num != 0:
    print("The number is not equal to zero")

marks1 = int(input("Enter marks1: "))
marks2 = int(input("Enter marks2: "))
marks3 = int(input("Enter marks3: "))
if marks1 >= 35 and marks2 >= 35 and marks3 >= 35:
    print("Student passed")

num = int(input("Enter num:"))
if num > 0:
    print("Positive")
if num < 0:
    print("Negative")
if num == 0:
    print("Zero")

# Take two numbers and print the greater number
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
if num1 > num2:
    print("First number greater")
if num2 > num1:
    print("Second number greater")

age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to vote")
if age < 18:
    print("Not eligible to vote")

num = (int(input("Enter num:")))
if num % 2 == 0 or num % 3 == 0:
    print("Number is divisible by 2 or 3")

# largest of the three numbers
a = int(input("Enter a : "))
b = int(input("Enter b : "))
c = int(input("Enter c : "))
if a > b and a > c:
    print("a is large")
if b > a and b > c:
    print("b is large")
if c > a and c > b:
    print("c is greater")

# if else statement
a = 33; b = 33
if a > b:
    print("a is greater than b")
else:
    print("both are equal")

number = 7
if number % 2 == 0:
    print("even")
else:
    print("odd")

username = "Pavani"
if len(username) > 0:
    print(f"welcome, {username}")
else:
    print("Error: Username cannot be empty")

# number is positive or negative
num = int(input("Enter num:"))
if num >= 0 :
    print("positive")
else:
    print("Negative")

# number is even or odd
number = int(input("enter number: "))
if number % 2 == 0:
    print("even")
else:
    print("odd")

# greater of two numbers
a = int(input("enter a:"))
b = int(input("enter b:"))
if a > b:
    print("a is greater")
else:
    print("b is greater")

# leap year
year = int(input("Enter year:"))
if year % 4 == 0:
    print("Leap year")
else:
    print("Not leap year")

# ATM withdrawal
balance = int(input("Enter balance:"))
amount = int(input("Enter amount:"))
if amount <= balance:
    print("withdrawal successful")
else:
    print("Insufficient balance")
 
# Movie ticket
age = int(input("Enter age:"))
if age >= 18:
    print("Adult ticket")
else:
    print("Child ticket")

# online shopping
shopping_amount = int(input("Enter Shopping amount : "))
if shopping_amount >= 1000:
    print("Free Delivery")
else:
    print("Delivery charge ₹50")

# Bus seat
seat = input("enter seat:")
if seat == "yes":
    print("Seat available")
else:
    print("Bus is full")

# Password Strength
length = int(input("Enter length:"))
if length >= 8:
    print("Strong password")
else:
    print("Weak password")

password = input("Enter password:")
if len(password) >= 8:
    print("Strong password")
else:
    print("Weak password")

# Bank Loan
age = int(input("Enter Age:"))
salary = int(input("Enter salary:"))
if age >= 21 and salary >= 25000:
    print("Loan eligible")
else:
    print("Loan not eligible")

# Elif Statement
a = 33
b = 33
if b > a:
    print("b is greater than a")
elif a == b:
    print("both are equal")

score = 70
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")

day = int(input("Enter day: "))
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
else:
    print("Weekends")

temperature = 2
if temperature > 30:
    print("It's hot outside")
elif temperature > 20:
    print("It's warm outside")
else:
    print("It's cold outside")

marks = int(input("Enter marks:"))
if marks > 85 and marks <= 100:
    print("excellent")
elif marks > 50 and marks <= 80:
    print("Good")
else:
    print("Study hard")

# ATM Withdrawal
balance = int(input("Enter Balance: "))
amount = int(input("Enter Amount: "))
if amount > balance:
    print("Insufficient balance")
elif amount == balance:
    print("Account balance will become zero")
else:
    print("Withdrawal successful")

# Electricity Bill
Units  = int(input("Enter Units : "))
if Units > 300:
    print("High usage")
elif Units >= 100 and Units <= 300:
    print("Medium usage")
else:
    print("Low usage")

# Movie ticket
age = int(input("Enter Age : "))
StudentID = input("Do you have a studentID?")
if age < 18:
    print("Child ticket")
elif age >= 18 and StudentID  == "Yes":
    print("Student Discount")
else:
    print("Regular ticket")

# Simple calculator
num1 = float(input("Enter num1 :"))
num2 = float(input("Enter num2 :"))
operator = input("Enter operator (+,-,*,/):")
if operator == "+":
    print("Result :",num1 + num2)
elif operator == "-":
    print("Result :", num1 - num2)
elif operator == "*":
    print("Result :", num1 * num2)
elif operator == "/":
    print("Result :", num1 / num2)
elif operator == "/" and num2 == 0:
    print(" cannot divisible by zero")
else:
    print("Invalid operator")

# Leap year
year = int(input("Enter Leap Year : "))
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a Leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")

# Triangle Type
a = int(input("Enter side 1 :"))
b = int(input("Enter side 2:"))
c = int(input("Enter side 3 :"))
if a + b <= c or a + c <= b or b + c <= a:
    print("Invalid triangle")
elif a == b == c:
    print("Equilateral triangle")
elif a == b or b == c or a == c:
    print("Isosceles triangle")
else:
    print("Scalene triangle")

#  Month Days
month = int(input("Enter Month:"))
if month == 4 or month == 6 or month == 9 or month == 11:
    print(" 30 days")
elif month == 2:
    print("28 or 29 days")
elif month >= 1 and month <= 12:
    print("31 days")
else:
    print("Invalid month")

# Character Check
ch = input("Enter Character:")
if ch >= 'A' and ch <= 'Z':
    print("Upper case")
elif ch >= 'a' and ch <= 'z':
    print("Lower case")
elif ch >= '0' and ch <= '9':
    print("Digits")
else:
    print("Special character")

# Vowel or Consonent
ch = input("Enter a single alphabet:")
if ch in "aeiouAEIOU":
    print("Vowel")
elif ch.isalpha():
    print("Consonant")
else:
    print("Invalid inputs")
    
#  Python Shorthand if
# one line if statement
name1 = "Dog"
name2 = "Dog"
if name1 == name2: print("Both equal")

a = 2
b = 330
print("A") if a > b else print("B")

a = 10
b = 20
bigger = a if a > b else b 
print("Bigger is",bigger)

a = 330
b = 330
print("A") if a > b else print("=") if a == b else print("B")

username = ""
display_name = username if username else "Guest"
print("Welcome,", display_name)

age = 12
print("The ticket price is 100") if age < 13 else print("The ticket price is 200")

age = 12
price = 100 if age > 13 else 200
print(price)

# Delivary charges
order_amount= 650
charge = 0 if order_amount >= 500 else 50
print(charge)

# water tank
water_level = 90
print("Tanl almost Full") if water_level >= 80 else print("Tank has Space")

#internet data
data_used = 1.5
data_limit = 1.0
print("data limit exceeded") if data_used > data_limit  else print("Data available")

#electricity Bill
units = 180
rate = 5 if units > 100 else 3
print(rate)

#Number check
number = int(input("Enter Number:"))
print("Divisible") if number % 5 == 0 else print("Not divisible") 

number = int(input("Enter Number:"))
result = "Divisible" if number % 5 == 0 else "Not dvisible"
print(result)

# mobile Battery
Battery =  int(input("Enter battery percentage:"))
print("Low battery") if Battery < 20 else print("Battery ok")

#file name
file_name = input("Enter file name:")
print("python file") if file_name.endswith(".py") else print("Different file type")

#password 
password = input("Enter password:")
print("valid format") if "@" in password else print("Add @ to password")

# python Logical operators
# combining multiple operators
age = 25
is_student = False
has_discount_code = True
if (age < 18 or age > 65) and not is_student or has_discount_code: print("Discount applies!")

ticket = True
id_card = False
print("Entry Allowed" if ticket and id_card else "Entry Denied")

#Library Access
banned = False
print("Access Granted") if not banned else print("Access Denied")

#Food Delivery
restaurant_open = True
online_payment = False
cash_payment = True
print("Place order") if restaurant_open and (online_payment or cash_payment) else print("Cannot order")

#Gaming
has_weapon = True
out_of_health = False
print("Continue Game" if has_weapon and not out_of_health else "Game over")

#weather Alert
rain_expected = False
wind_speed = 65
print("Weather Alert") if rain_expected or wind_speed >= 50 else print('Normal weather')

#smart parking
slot = False
vehicle = True
emergency = True
print("Parking Allowed") if slot and not vehicle or emergency else print("Parking denied")

#Airport security
boarding = True
passport = False
special_clearance = False
print("Proceed") if (boarding and passport) or special_clearance else print("Stop")

# Python Nested if
x = 400
if x > 250:
    print("Above 250,")
    if x > 500:
        print("and also above 500")
    else:
        print("but not above 500.")

# licence
age = 21
has_license = True
if age >= 18:
    if has_license:
        print("You can drive")
    else:
        print("you need a license")
else:
    print("you are too young to drive")

# Multiple Levels of Nesting
score = 80
attendance = 90
submitted = True
if score >= 60:
    if attendance >= 80:
        if submitted:
            print("Pass with good standing")
        else:
            print("Pass but missing assignment")
    else:
        print("Pass but low attendance")
else:
    print("D0 hard work")

# Nested if VS Logical operators
temparature = 25
is_sunny = True
if temparature > 20:
    if is_sunny:
        print("Perfect beach weather!")

temparature = 100
is_sunny = True
if temparature > 100 and is_sunny:
    print("Perfect Beach Weather")

# Login
username = "Emil"
password = "python123"
is_active = True
if username:
    if password:
        if is_active:
            print("login successful")
        else:
            print("Acount is not active")
    else:
        print("password required")
else:
    print("username required")

# Grade calculation
score = 92
extra_credit = 5
if score >= 90:
    if extra_credit > 0:
        print("A+ grade")
    else:
        print("A grade")
elif score >= 80:
    print("B grade")
else:
    print("C grade or below")

i = 13
if(i == 13):
    if(i<15):
        print("i is smaller than 15")
    if(i<12):
        print("i is smaller than 12 too")
    else:
        print("i is greater than 12 and smaller than 15")

# software deployment
review_approved = True
tests_passed = True
if review_approved:
    if tests_passed:
        print("Deployment successful")
    else:
        print("Deployment blocked: tests failed")
else:
    print("Deployment blocked:review pending")

# server monitoring
server_online = True
cpu_usage = 85
if server_online:
    if cpu_usage > 80:
        print("high CPU")
    else:
        print("normal")
else:
    print("server offline")   

# IT support ticket
ticket_open = True
priority = "high"
if ticket_open:
    if priority == "high":
        print("Urgent support")
    else:
        print("Normal suppport")
else:
    print("Ticket closed") 
    
 # Employee access
employee_logged = True
role = "admin"
if employee_logged:
    if role == "admin":
        print("admin access")
    else:
        print("limited access")
else:
    print("login required")
    
# student scholarship eligibility
attendance = 90
marks = 80
financial_need = True
if attendance >= 75:
    if marks >= 90:
        print("excellent scholarship eligible")
    elif marks >= 80:
        print("scholarship eligible")
    elif marks >= 50:
        if financial_need:
            print("scholarship eligible based on financial need")
        else:
            print("financial eligible not satisfied")
    else:
        print("not eligible - low marks")
else:
    print("not eligible - Attendance below 75%")

# software deployemnt approval
code_submitted = True
test_passed = False
manager_approval = True
if code_submitted:
    if test_passed:  
        if manager_approval:
            print("deployment successful")
        else:
            print("waiting for approval")
    else:
        print("deployment rejected")
else:
    print("cannot deploy")

# shopping item availability
stock = int(input("enter stock : "))
if stock > 0:
    choice = input("Do you want to buy? (yes/no):")
    if choice == "yes":
        print("order placed")
    else:
        print("order cancelled")
elif stock == 0:
    print("out of stock")
else:
    print("Invalid stock quantity")

# Exam Result
marks = int(input("enter marks : "))
if marks >= 35:
    practical = input(" Is practical exam  completed ? (yes/no):")
    if practical == "yes":
        print("pass")
    else:
        print("Practical exam pending")
elif marks >= 0:
    print("fail")
else:
    print("Invalid marks")

num = int(input("Enter num:"))
result = "positive" if num > 0 else "negative" if num < 0 else "zero"
print(result)

age = int(input("enter age:"))
print("adult") if age >= 18 else print("Teenager") if age >=13 else print("child")

num1 = int(input("enter num1:"))
num2 = int(input("enter num2:"))
result = "first greater" if num1 > num2 else ("second greater" if num2 > num1 else "both are equal") 
print(result)

username = input("Enter username:")
password = input("enter password:")
result = "Login successful" if username == "pavani" and password == "1234" else "Invalid username" if username != "pavani" else "invalid password"
print(result)

# Employee performance
performance = int(input("enter performance:"))
result = ("excellent" if performance >= 90 else "good" if performance >= 75 else "average" if performance >= 50 else "poor")
print(result)

# python pass statement
age = 20
if age < 18:
    pass                   # pass is a null operation - nothing happens when it executes. It serves as s placeholder for future code during development, It put to avoid getting error.
else:
    print("Access granted")

value = 50
if value < 0:
    print("negative value")
elif value == 0:
    pass
else:
    print("positive value")

# Using pass with function
def calculate_discount(price):
    pass         # implement discount logic
                 # function exists but doesn't do anything yet
