# compound interest 

# p = int(input("enter principle amount:"))
# r = float(input("enter your rate of interest:"))
# t = int(input("enter your time in years:"))

# print(f"your compound interest is {p * (1 + r/100) ** t - p}")

#COMPARISION OPERATORS PROBLEM STATEMENT
# q.1 check whether a number is present in the range of 10 to 100 or not ?
# n = int(input("Enter a number: "))

# for i in range(10, 100):
#     if(i == n):
#         print("Number is present in the range")
#         break
# else:
#     print("Number is not present in the range")

# q.2 check whether two strings are equal or not ?
# n = "string"
# m = "String"
# if(n == m):
#     print("Both are equal")

# else:
#     print("Both are not equal")

#LOGICAL OPERATORS PROBLEM STATEMENT

#Q.1 check whether a number is present in the range of 1 to 50 or not ?
# n = int(input("Enter a number: "))
# if(n > 1 and n <= 50):
#     print("Number is present in the range")
# else:
#     print("Number is not present in the range")

# Q.2 check whether a person is eligible for discount or not ?
# n = int(input("Enter a number: "))

# if(n<18):
#     print("You are not eligible to discount")

# elif(n>60):
#     print("You are not eligible to discount")
# else:
#     print("You are eligible to discount")

#Q.3 check whether a number is not equal to zero using (not)
# n = int(input("Enter a number: "))

# if(not n == 0 ):
#     print("Number is not zero")

# else:
#     print("Number is zero")

#Q.4 Check whether a student passed both Maths and Science (marks >= 33).
# 
# maths = int(input("Enter Maths marks: "))
# Science = int(input("enter Science marks: "))

# if(maths >= 33 and Science >= 33):
#     print("Student is passed in both subjects")

# else:
#     print("Student is failed in one or both subjects")

#BITWISE OPERATORS
#1. find the result of 5 & 3
#2. find the result of 5 | 3
#3. find the result of 5 ^ 3
#4. find the result of 5<<3
#5. find the result of 5>>3

#PRACTIcE SET 2
#Q.1 check whether both numbers are not equal or not 
#Output should be in boolean values (True or False)

# n = int(input("Enter first number: "))
# m = int(input("Enter second number: "))
# print(n != m)


# Q.2 take a number as input and add 10 to it using assignment operator
# input :25
# output : 35

# n = int(input("Enter a number: "))
# n += 10
# print(n)

# Q.3 Subtract using assignment
# take a number as a input and subtract 5 from it using assignment operator
# input : 30
# output : 25

# n = int(input("Enter a number: "))
# n -= 5
# print(n)


#Q.4 check greater than or equal to

# n = int(input("Enter a number: "))
# m = int(input("Enter another number: "))

# print(n >= m)


#Q.5 take input of 2 numbers and check whether both numbers are equal

# n = int(input("Enter a number: "))
# m = int(input("Enter another number: "))
# print(n == m)


# Q1  create two variabels refrencing the same list. check them using (is)

# list1 = [6, 7 , 8]
# list2 = list1

# print(list2 is list1)

#Q.2 create two separate list with identicle values . Check them using is and ==.

# a = [6, 7,"apple"]
# b = [6, 7,"apple"]

# print(a is b )
# print(a == b)

#      PRACTICE CHALLENGE
#Q.1 TAKE A NUMBER FROM A USER AND CHECK WHETHER :

# IT IS EVEN OR ODD
# .IT IS POSITIVE NEGATIVE OR Zero
# .IT IS DIVISIBLE BY BOTH 3 AND  5
# IT IS GREATER THAN 100

# n = int(input("enter a number: "))

# # for even or odd
# if n%2 == 0:
#     print("it is a even number")
# else:
#     print("it is an odd numbet")

# # for positive negative or zero
# if n > 0:
#     print("positive number")

# elif n < 0:
#     print("negative number")

# else:
#     print("value is zero")

# # for n is divisible by both 3 and 5
# if n%3 == 0 and n%5 == 0:
#     print(f"{n} is divisible by both 3 and 5")

# else:
#     print(f"{n} is not divisible by both of them")
          
#  # for greater tham 100         
# if n > 100:
#     print(f"{n} is greate than 100")
# else:
#     print(f'{n} is less than 100')


#Q.3 TAKE MARKS FROM THE USER AND CHECK

# marks = int(input("enter your marks: "))

# if marks >= 33 and marks <= 100:
#     print("your are passed ")

# elif marks < 0 or marks > 100:
#     print("you are  above or below  the range of marks ")

# else:
#     print("Fail")

    # Q sum of n natural numbers

# n = int(input("enter a number: "))
# sum = 0
# for i in range(1,n+1):
#     sum += i
# print(sum)

     # for whole number

# n = int(input("Enter a number: "))
# sum = 0
# for i in range(0,n+1):
#     sum += i
# print(sum)


  # factorial of any number
# n = int(input("Enter a number: "))
# fact = 1
# for i in range(1,n+1):
#     fact *= i
# print(fact)



# n = int(input("Enter a number: "))
# odd_sum = 0
# even_sum =0
# for i in range(1,n+1):
#     if i %2 == 0:
#         even_sum+=i
#     else:
#         if i %2 != 0:
#             odd_sum += i
# print(f"sum of even no is:{even_sum}, and sum of odd nuum is:{odd_sum}")

               #
# n = int(input("Enter a number: "))
# odd_sum = 0
# even_sum =0
# for i in range(1,n+1):
#     if i %2 == 0:
#         even_sum += i
#     else:
#         odd_sum += i

# print(f"your even number is :{even_sum}, and your odd sum is: {odd_sum}")


         # sum of
# n = int(input("Enter a number: "))

# sum = 0

# for i in range(1,n+1):
#     if i % 3 == 0 or i % 5 == 0:
#         sum += i
#         print(sum)

        #(or)
# n = int(input("Enter a number: "))

# for i in range(1,n+1):
#     if i % 3 == 0 or i % 5 == 0:
#         print(i)


# n = int(input("enter a number: "))

# for i in range(1,n+1):
#     if n % i == 0:
#         print(i)

n = int(input("enter a number: "))
count = 0
for i in range(1,n+1):
    if n % i == 0:
        count += 1
if count == 2:
    print("prime number")
else:
    print("not a prime number")