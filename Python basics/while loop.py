i = 1
while i < 6:
    print(i)
    i += 1        # i = i+1

i = 1
while i <= 5:
    print("PAVANI")
    i = i+1


i = 1
while i <= 5:
    print(i,"Pavani")
    i += 1

name = "Pavani"
i = 1
while i <= 5:
    print(name)
    i += 1

name = "Python"
i = 0
while i < len(name):
    print(name[i])
    i += 1

i = 1
while i < 6:
    print(i)
    if i == 3:
        break         # break statement can use to stop the loop even if the while condition true.
    i += 1

i = 0
while i < 6:
    i += 1
    if i == 3:
        continue     # continue statement can stop the current iteration and continue with thw next.
    print(i)

i = 1
while i < 6:
    print(i)
    i += 1
else:
    print("i is no longer less than 6")

i=10
while i >=1:
    print(i)
    i =i-1

# even numbers
i = 1
while i <= 20:
    if i % 2 == 0:
        print(i,"even")
    i += 1

# odd numbers
i = 1
while i <= 20:
    if i % 2 != 0:
        print(i, "odd")
    i += 1

num = int(input("Enter num:"))               
while num <= 10:                     
    if num % 2 == 0:              
        print(num,"even")              
    else:                                  
        print(num,"odd")
    num += 1

num = int(input("enter num:"))
i = 1
while i <= num:
    if i % 2== 0:
        print(i,"even")
    else:
        print(i,"odd")
    i += 1

i = 5
while i <= 50:
        print(i)
        i += 5

# seven table
i = 1
while i<= 10:
    print(7 * i)
    i += 1

# multiplication table
num = int(input("enter num:"))
i = 1
while i <= 10:
    print(num ,"x" ,i ,"=", num * i)
    i += 1
   
i = 1
while i <= 5:
    print(i , "square =", i * i)
    i += 1

num = int(input("Enter num:"))
i = 1
total = 0
while i <= num:
    total += i
    i += 1
print("sum=",total)

num = int(input("enter a num: "))
count = 0
while num > 0 :
    num = num // 10
    count += 1
print("total digit =",count)

correct_password = "hello123"
password = input("enter password: ")
while password != correct_password:
              print("Incorrect password. Try again")
              password = input("enter password:")
print("login successful")

number = int(input("enter number:"))
reverse = 0
while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10
print("reversed number =",reverse)

#Palindrome number
num = int(input("enter num:"))
original = num
reverse = 0
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10
if original == reverse:
    print("palindrome number")
else:
    print("not a pallindrone number")

# Palindrome name
name = input("enter name :")
original = name
reverse = ""
i = len(name)-1
while i >= 0:
    reverse += name[i]
    i -= 1
if original == reverse:
    print("Palindrome name")
else:
    print("Not a palindrome name")

# sum of digits of a number
num = int(input("enter num:"))
total = 0 
while num > 0:
    digit = num % 10
    total += digit
    num = num // 10
print("Sum of digits =", total)

# prime number
num = int(input("enter num:"))
i = 2
is_prime = True
if num <= 1:
    is_prime = False
else:
    while i < num:
        if num % i == 0:
            is_prime = False
            break
        i += 1
if is_prime:
    print(num,"is prime number")
else:
    print(num,"is not prime number")

# star pattern
i = 1
while i <= 5:
    print("*" * i)
    i += 1

i = 1
while i <= 5:
    print("*" * 5)
    i += 1

i = 1
while i <= 5:
    j = 1
    while j <= i:
        print(j, end="")
        j += 1
    print()
    i = i+1

# largest digit in a number
num = int(input("Enter Num: "))
largest = 0
while num > 0:
    digit = num % 10
    if digit > largest:
        largest = digit
    num = num // 10
print("Largest digit=", largest)

# Fibonacci series
num = int(input("Enter a num:"))
a=0;b=1;i=0
while i < num:
    print(a)
    c = a + b
    a = b
    b = c
    i += 1

# continue statement
i = 1
while i <= 15:
    if i == 7:
         i += 1
         continue
    print(i,end=" ")
    i += 1
print()

i = 1
while i <= 10:
    if i % 2 != 0:
        i += 1
        continue
    print(i)
    i += 1

# skip multiples of 3
i = 1
while i <= 20:
    if i % 3 == 0:
        i += 1
        continue
    print(i)
    i += 1

#  skip divisible by 5
i = 1
while i <= 30:
    if i % 5 == 0:
        i += 1
        continue
    print(i)
    i += 1

# skip numbers between 5 and 10
i = 1
while i <= 20:
    if i >= 5 and i <= 10:
        i += 1
        continue
    print(i)
    i += 1

i = 1
while i <= 10:
    if i == 5 or i == 10:
        i += 1
        continue
    print(i)
    i += 1

# break statement
i = 2
while i<=30:
    if i == 20:
        break
    print(i,end=" ")
    i += 2
print()

# stop when user enter 0
while True:
    num = int(input("enter num:"))
    if num == 0:
        break
    print("you entered:",num)
print("loop stopped")    

# asking for num untill a negative is entered
while True:
    num = int(input("enter num: "))
    if num < 0:
        break
    print("entered num:", num)
print('Negative number entered. Loop stooped')

# password
correct_password="12"
while True:
    password = input("enter password:")
    if password == correct_password:
        print("Login successful")
        break
    else:
        print("Incorrect password.")

# ATM menu 
balance = 5000
while True:
    print("\n--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("Your balance is:", balance)
    elif choice == 2:
        amount = int(input("Enter deposit amount: "))
        balance += amount
        print("Amount deposited successfully")
        print("Updated balance:", balance)
    elif choice == 3:
        amount = int(input("Enter withdrawal amount: "))
        if amount <= balance:
            balance -= amount
            print("Please collect your cash")
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance")
    elif choice == 4:
        print("Thank you for using ATM")
        break
    else:
        print("Invalid choice")    

i = 1
while i <= 5:
    print(i)
    i += 1
    if i == 5:
        break
else:
    print("The while loop exhausted")

# fibonacci number using if,elif,else
terms = int(input("enter the term:"))
a = 0
b = 1
count = 0
if terms <= 0:
    print("Please enter a valid integer")
elif terms == 1:
    print("Fibpnacci Sequence upto",terms,":")
    print(a)
else:
    print("Fibonacci sequence:")
    while count < terms:
        print(a, end=" ")
        c = a + b
        a = b
        b = c
        count += 1
    print()

# Guess the number
secret_num = 1
while True:
    guess = int(input("enter num:"))
    if guess == secret_num:
        print("correct! You guessed it.")
        break
    else:
        print("wrong guess!")

# Menu-driven calculator
while True:
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 5:
        print("Calculator closed.")
        break
    elif choice < 1 or choice > 4:
        print("Invalid choice.")
        continue
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    if choice == 1:
        print("Result =", num1 + num2)
    elif choice == 2:
        print("Result =", num1 - num2)
    elif choice == 3:
        print("Result =", num1 * num2)
    elif choice == 4:
        if num2 != 0:
            print("Result =", num1 / num2)
        else:
            print("Cannot divide by zero.")
    

