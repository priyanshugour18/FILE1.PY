""" While loop"""


       ## separat4 the digits using while loop
# n = int(input("enter value: "))

# while n > 0:
#     print(n%10)
#     n = n // 10


       ## sum of all the digits
# n = int(input("enter value: "))
# sum = 0
# while n > 0:
#     sum = sum + n % 10
#     n = n // 10
# print(sum)


       ## print reverse of number and compare it is palindrome or not
# n = int(input("enter numbers: "))
# original = n
# rev = 0
# while n > 0:
#     digit = n % 10
#     rev = rev *10 + digit
#     n = n // 10
# print(rev)

# if original == rev:
#     print("palindrome number")
# else:
#     print("not a palindrome number")


       ## print number from 1 to 10 using while loop
# i = 1

# while i <=10:
#   print(i)
#   i += 1


       ## reverse the number 
# i = 10

# while i >= 1:
#     print(i)
#     i -= 1


       ## print prime numbers from 1 to 20 
# i = 2

# while i <= 20:
#     print(i)
#     i += 2
         
       ## print odd numbers from 1 to 50
# i = 1

# while i <= 50:
#     print(i)
#     i += 2


       ## calculate sum of numbers from from 1 to 10
# i = 1
# sum = 0

# while i <= 10:
#     sum += i
#     i += 1
# print(sum)


       ## print multiplication tablr of a number
# n = int(input("enter a number: "))

# i = 1

# while i <= 10:
#     print(n, "x", i, "=", n*i)
#     i += 1


       ##take a number from user and print its factorial
# n = int(input("enter a number:")
# fact = 1
# i = 1

# while i <= n:
#     fact = fact * i
#     i += 1
# print(fact)


       ## count how many digit are present in number
# n = int(input("enter a number: "))

# count = 0
# while n > 0:
#     n = n//10
#     count += 1
# print("total count is",count)


       ## find the sum of all digits of a number
# n = int(input("enter number: "))

# sum = 0

# while n > 0:
#     sum = sum + n % 10
#     n = n//10
# print(sum)


       ## reverse a number like palindrome
#n = int(input("enter a number: "))
# n = 1001
# rev = 0

# while n > 0:
#     rev = rev *10 + n % 10
#     n = n//10
# print(rev)


       ## hard
       ##keep asking the user to enter a number untill they enter 0
# n = int(input("enter a number: "))

# while n != 0:
#     print("you entered:", n)
#     n = int(input("enter another number: "))

# print("program stopped")


       ##find the largest nuumber in a gven number 
# num = int(input("enter number: "))

# largest = 0

# while num > 0:
#     digit = num % 10

#     if digit > largest:
#         largest = digit

#     num = num // 10

# print("largest number =", largest)


        ##strong number

# n = int(input("enter number: "))
# original = n
# sum = 0
# while n > 0:
#    digit = n % 10
#    fact = 1

#    for i in range(1,digit+1):
#       fact = fact * i
#    sum += fact
#    n = n // 10

# if original == sum:
#    print("your number is strong")
# else:
#    print("your number is not strong")

      
        ##find all the digits that are prime in a number

# n = int(input("enter a number: "))
# while n > 0:
#    digit = n % 10
#    if digit == 2 or digit == 3 or digit == 5 or digit == 7:
#       print(digit)
#    n = n//10
    
           #or
# n = int(input("enter number: "))
# while n > 0:
#     digit = n % 10

#     if digit in (2,3,5,7):
#         print(digit)
#     n = n//10


     ## find all the prime number in a range
# n = int(input("tell your range: "))
# for j in range(2,n+1):
#     n = j
#     for i in range(2,n//2+1):
#         if n % i == 0:
#             break
#     else:
#        print(n)


         # palindrome using for loop
# n = int(input("enter number: "))
# original = n
# rev = 0

# for i in range(len(str(n))):
#     rev = rev *10 + n % 10
#     n = n //10

# if original == rev:
#     print("palindrome")
# else:
#     print("not a palindrome")


    # armstrong number
    # an armstrong numbetr is a number whose sum of digit raised to the power of the total number
   # of digits equals the original number
# ex - 1**3 + 5**3 + 3**3 = 153
# 

# n = int(input("enter number: "))

# n = int(input("enter number: "))
#original = n
# digits = len(str(n))
# sum = 0

# while n > 0:
#     digit = n % 10
#     sum = sum + digit**digits
#     n = n // 10
# if original == sum:
#     print('armstrong number')
# else:
#     print("not a armstrong number")


     # strong number

#
# original = n
# sum = 0
# while n > 0:
#     digit = n % 10
#     fact = 1
#     for i in range(1,digit+1):
#         fact *= i
#     sum += fact
#     n = n // 10
# if original == sum:
#     print("strong number")
# else:
#     print("not a strong number")


    
    ##  print all the strong number in a range (1, n)
n = int(input("enter number: "))

for i in range(1,n+1):
    n = i
    sum = 0

    while n > 0:
       digit = n % 10


       fact = 1
       for j in range(1,digit+1):
           fact *= j

       sum += fact
       n = n // 10

    if sum == i:
       print(i)

