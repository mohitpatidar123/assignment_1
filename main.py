 # Basic if else problems:-
#1. Write a program to check whether a number is positive, negative, or zero.

n=int(input("enter a number"))
if(n>0):
    print("number is positive")
elif(n<0):
    print("number is negative")
else:
    print("number is zero")


#2. Write a program to check whether a number is even or odd.
n=int(input("enter a number"))
if(n%2==0):
    print(f"{n} is even")
else:
    print(f"{n} is odd")



# 3. Write a program to check if a given year is a leap year or not.
year=int(input("enter a year"))
if(year%4==0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

#4. Write a program to find the greatest of two numbers.

n1=int(input("enter a number"))
n2=int(input("enter a number"))
if(n1>n2):
    print(f"{n1} is greater than {n2}")
elif(n1<n2):
    print(f"{n2} is greater than {n1}")
else:
    print("Both numbers are equal")

#5. Write a program to check whether a person is eligible to vote (age >= 18).
age=int(input("enter age"))
if(age>=18):
    print("you are elegible for vote")
elif(age<0):
    print("enter valid age")
else:
    print("you are not eligible for vote")


#6. Write a program to check whether a given character is a vowel or consonant.
n=input("enter a character")
if(n.isalpha() and len(n)==1):
    n.lower()
    if(n=="a" or n=="e" or n=="i" or n=="o" or n=="u"):
        print(f"{n} is vowel")
    else:
        print(f"{n} is a consonant")
else:
    print("invalid character")


#7. Write a program to check if a number is divisible by 5.
n=int(input("enter a number "))
if(n%5==0):
    print(f"{n} is divisible by 5")
else:
    print(f"{n} is not divisible by 5")


#8. Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit number.
n=int(input("enter a number"))
count=0
temp=n
while(temp!=0):
    temp=temp//10
    count+=1
if(n==0):
    print(f"{n} is single digit number")
elif(count==1):
    print(f"{n} is a single digit number ")
elif(count==2):
    print(f"{n} is a two digit number ")
else:
    print(f"{n} is more than two digit number")



#9. Write a program to check whether a student has passed or failed (passing marks = 40).
marks=float(input("enter a number"))
if(marks>=0 and marks<=100):
    if(marks<40 and marks>=0):
        print("failed")
    else:
        print("pass")
else:
    print("invalid marks")



#10. Write a program to find whether the entered number is a multiple of both 3 and 7.
n=int(input("enter number"))
if(n%3==0 and n%7==0):
    print(f"{n} is multiple of both")
else:
    print(f"{n} is not multiple of both")	


# Ladder If & Nested If:
#1. Write a program to find the greatest among three numbers.
n1=int(input("enter number"))
n2=int(input("enter number"))
n3=int(input("enter number"))
if(n1>n2 and n1>n3):
    print(f"{n1} is greater")
elif(n2>n1 and n2>n3):
    print(f"{n2} is greater")
else:
    print(f"{n3} is greater")

#2. Write a program to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+).
age=int(input("enter age"))
if(age>0):
    if(age<13):
        print("Child")
    else:
        if(age>=13 and age<=19):
            print("Teenager")
        else:
            if(age>=20 and age<=59):
                print("Adult")
            else:
                print("Senior")
else:
    print("enter a valid age")
    

# 3. Write a program to assign grades based on marks:
# 90-100: A,
# 75-89: B,
# 50-74: C,
# 35-49: D,
# <35: Fail.

marks=float(input("enter a marks"))
if(marks>=0 and marks<=100):
    if(marks<35):
        print("Fail")
    elif(marks>=35 and marks<=49):
        print("Grade D")
    elif(marks>=50 and marks<=74):
        print("Garde C")
    elif(marks>=75 and marks<=89):
        print("Grade B")
    else:
        print("Grade A")
else:
    print("enter valid marks")


#5. Write a program to check if a character is uppercase, lowercase, digit, or special symbol.
ch=input("enter a character")
if(ch.islower()):
    print("lower case")
elif(ch.isupper()):
    print("upper case")
elif(ch.isdigit()):
    print("Digit")
else:
    print("special character")


# 6. Write a program to calculate electricity bill based on units:
# Up to 100 units: ₹5 per unit,
# 101–200 units: ₹7 per unit,
# Above 200 units: ₹10 per unit.

units=int(input("enter units"))
if(units>=0):
    if(units>=0 and units<=100):
        print(f"your bill is {units*5}")
    elif(units>=101 and units<=200):
        print(f"your bill is {units*7}")
    else:
        print(f"your bill is {units*10}")
else:
    print("enter valid units")

#7. Write a program to determine the largest of four numbers using nested if.
n1=int(input("enter a number"))
n2=int(input("enter a number"))
n3=int(input("enter a number"))
n4=int(input("enter a number"))
if(n1>n2):
    if(n1>n3):
        if(n1>n4):
            print(n1,"is greater ")
        else:
            print(n4,"is greater")
    else:
        if(n3>n4):
            print(n3,"is greater")
        else:
            print(n4,"is a greater")
else:
    if(n2>n3):
        if(n2>n4):
            print(n2,"is greater")
        else:
            print(n4,"is greater")
    else:
       if(n3>n4):
           print(n3,"is greater")
       else:
           print(n4,"is greater")

#8. Write a program to check if a given year is a century year and also a leap year.
year=int(input("enter a year"))
if(year%100==0):
    if(year%400==0):
        print("year is leap and century year")
    else:
        print("year is century year but not a leap year")
else:
    if(year%4==0):
        print("year is leap year but not a century year")
    else:
        print("year is neither leap nor century year")



# 9. Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9),
# Obese (30+).
w=float(input("enter your weight(in KG)"))
h=float(input("enter your height (in meters)"))
BMI=w/(h**2)
if(BMI<18.5):
    print("you are underweight")
elif(BMI>=18.5 and BMI <=24.9):
    print("you are normal")
elif(BMI>=25 and BMI<=29.9):
    print("you are overweight")
else:
    print("your are Obese")


#10.Write a program to display the smallest number among three using nested if.
n1=int(input("enter a number"))
n2=int(input("enter a number"))
n3=int(input("enter a number"))
if(n1<n2):
    if(n1<n3):
        print(n1,"is smallest")
    else:
        print(n3,"is smallest")
else:
    if(n2<n3):
        print(n2,"is smallest")
    else:
        print(n3,"is smallest")

# For Loop Problems:
# 1. Write a program using a for loop to print all Armstrong numbers between 100 and 999. (Armstrong number:
# sum of cubes of digits equals the number itself. Example: 153 => 1^3+5^3+3^3 = 153).
for i in range(100,1000):
    temp=i
    armstrong=0
    for j in str(i):
        temp2=int(j)
        armstrong=armstrong+temp2**3
    if(armstrong==temp):
        print(f"{temp} is armstrong number")


#3. Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits
#should not exceed 10.
for i in range(1,500):
    if(i%3==0):
        sum=0
        for j in str(i):
            temp=int(j)
            sum+=temp
        if(sum<10):
            print(i)

# 5. Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once)
# using a for loop.
n=input("enter a string")
m=n.upper()
count=0
for i in range(65,91):
    if(chr(i) in m):
        count+=1
if(count==26):
    print("string is pangram")
else:
    print("string is not a pangram")

# 7. Write a program that accepts a number from the user and prints whether it is a Harshad number (number
# divisible by the sum of its digits) using a for loop.
n=int(input("enter a number"))
sum=0
for i in str(n):
    temp=int(i)
    sum+=temp
if(n%sum==0):
    print("harshad number")
else:
    print("not a harshad number")


# 9. Write a program using a for loop to display the sum of the series:
# 1^2 + 2^2 + 3^2 + ... + n^2
n=int(input("enter a number"))
sum=0
for i in range(n+1):
    sum+=i**2
print(sum)



# 10. Write a program that accepts a number from the user and prints whether it is a Strong number (sum of
# factorials of digits = number itself) using a for loop. Example: 145 => 1! + 4! + 5! = 145.
n=int(input("enter a number"))
sum=0
for j in str(n):
    temp=int(j)
    fact=1
    for i in range(1,temp+1):
       fact*=i
    sum+=fact
if(n==sum):
    print("strong number")
else:
    print("not a strong number")



# While Loop Problems:
# 11. Write a program using a while loop to find the reverse of a number and check if the reversed number is
# prime. Example: Input = 73 → Reverse = 37 → Prime.
n=int(input("enter a number"))
temp=n
rev=0
while(n!=0):
    l=n%10
    rev=rev*10+l
    n//=10
count=0
print(f"reverse of {temp} is {rev}")
for i in range(2,rev):
    if(rev%i==0):
        count+=1
if(count==0):
    print(f"{rev} is a prime number")
else:
    print(f"{rev} is a not a prime number")
# 12. Write a program that continues to accept numbers from the user until the sum of digits of all numbers
# entered becomes greater than 100.
sum=0
while(sum<=100):
    n=int(input("enter a number"))
    for i in str(n):
        temp=int(i)
        sum+=temp
    print(sum)

# 13. Write a program using a while loop to check whether a number is a Duck number (a number containing zero
# but not starting with zero, e.g., 202, 1203).
n=int(input("enter a number"))
while(n>0):
    l=n%10
    if(l==0):
        print("number is duck")
        break
    n//=10
else:
    print("not a duck number")

# 16. Write a program to repeatedly accept a string from the user until the string entered is a palindrome.
while(True):
    n=input("enter a string")
    lns=len(n)
    s=""
    for i in range(len(n)):
        s+=n[lns-1]
        lns-=1
    if(n==s):
        break



# 20. Write a program to simulate an ATM machine using a while loop where a user can:
# • Check balance
# • Deposit money
# • Withdraw money (only if balance is sufficient)
# • Exit
# Continue until the user chooses to exit
balance=10000
while(True):
    print('''
    press 1 for check balance
    press 2 for deposit money
    press 3 for withdraw
    press 4 for exit
    ''')
    ch=int(input("enter your choice"))
    if(ch==1):
        print(f"your balance {balance}")
    elif(ch==2):
        amt=int(input("enter amount"))
        if(amt>0):
            balance+=amt
            print("amount successfuly diposited")
        else:
            print("enter a valid amount")
    elif(ch==3):
        wdamt=int(input("enter amount"))
        if(wdamt<=balance and wdamt>=100):
            balance-=wdamt
            print("collect amount")
        else:
            print("please enter valid amount")
    elif(ch==4):
        break
    else:
        print("enter valid choice")