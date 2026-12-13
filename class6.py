# f = 'data'
# s = 'science'

# print(f + ' ' + s)
# print(f * 10)
# print(len(f))


# name = "Anurag    "
# print(name.lower())
# print(name.upper())
# print(name.title())

# print(name.strip())


# Check whether a number is a palindrome


# n = int(input("Enter a number: "))

# original = n
# reverse = 0

# for i in range(len(str(n))):
#     digit = n % 10
#     reverse = reverse * 10 + digit
#     n = n // 10

# if original == reverse:
#     print("Palindrome number")
# else:
#     print("Not a palindrome number")

              # 
# text = input('enter a string:')
# target = input('enter your target :')
# count = 0

# for ch in text:
#     if ch == target:
#         count += 1
#         print(ch)
# print(count)

         #
# str = "prie9irnewfewg"
# count = str.count("i")

# print(count)


         # reverse a string using for loop
# str = input("enter your str: ")
# rev = " "

# for i in str:
#     rev = i + rev
# print(rev)
          

          # largest number in list
# list = [1,2,3,4,5,9]
# largest = list[0]

# for i in list:
#     if  i > largest:
#         largest = i
# print(largest)

      # lowest number in list
# list = [1,2,3,4,5,9]
# lowest = list[0]

# for i in list:
#     if  i < lowest:
#       lowest = i
# print(lowest)

   # second largest
# num = [10,20,30,40,50]

# largest = 0
# second = 0

# for i in num:
#     if i > largest:
#         second = largest
#         largest = i
#     elif i > second and i != largest:
#         second = i
# print("second largest is",second) 


     # print square of number
# n = int(input("enter number: "))

# for i in range(1,n+1):
#     print(i**2)


    #  cube of number
# n = int(input("enter number: "))

# for i in range(1,n+1):
#     print(i**3)

         # count number of digit
# n = int(input("enter number: "))
# count = 0 

# for i in range(len(str(n))):
#     count += 1
# print(count)


   # sum of a digit 
# n = int(input("enter number: "))
# sum = 0

# for i in str(n):
#     sum = sum + int(i)
# print(sum)


    # reverse of str and find palindrome
# str = "madam"
# rev = ""

# for i in str:
#     rev = i + rev
# if rev == str:
#     print("palindrome")
# else:
#     print("not palindrome")
