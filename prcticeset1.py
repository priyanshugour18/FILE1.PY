"""
# Q1. Count Numbers Divisible by Both 3 and 5
#
# Take an integer N as input and count how many numbers from 1 to N
# are divisible by both 3 and 5 (multiples of 15).
#
# Example:
# Input: 35
# Output: 2
# (Explanation: The numbers are 15 and 30. Total count = 2)
"""


# n = int(input('Enter your number'))
# count = 0

# for i in range(1, n+1):
#     if (i%3== 0) and (i % 5 == 0):
#         count = count + 1
#         # print(i)
# print(count)










"""
# Q4. Sum of Odd Numbers from 1 to N
#
# Take an integer N as 
# input and calculate the sum of all odd numbers from 1 to N.
#
# Example:
# Input: 10
# Output: 25
# (Explanation: 1 + 3 + 5 + 7 + 9 = 25)
"""


# 1 1 1 1 1 1 = count of odd numbers 

# 1 2 3 4 5 6 7= sum of odd

# n = int(input('Enter yuour number'))
# sum_of_odd_numbers = 0
# for i in range(1, n+1):
#     if i%2 !=0:
#         sum_of_odd_numbers = sum_of_odd_numbers + i
# print(f' Sum of odd numbers is {sum_of_odd_numbers}')








"""
# Q6. Count Vowels in a String
#
# Take a string as input 
# and count how many vowels (a, e, i, o, u) are present in it.
# Check both lowercase and uppercase 
# vowels without using any string functions.
#
# Example:
# Input: "AbhiSHEK"
# Output:
# Total vowels: 3  (A, i, E)
"""

# text = "abhieeSHEK"
# count = 0
# for i in text:
#     if i not in 'aeiouAEIOU':
#         count +=1
# print(count)

# for i in text:
#     if i =='a' or i =='e' or i=='i' or i =='o' or i =='u' or i=='A' or i=='E':
#       count = count + 1
# print(count)







"""
# Q7. Count Occurrences of a Character in a String
#
# Take a string and a target 
# character as input from the user.
# Count how many 
# times that character appears in the string using a loop.
# (Do not use any built-in functions)
#
# Example:
# Enter string: banana
# Enter character to search: a
# Output:
# 'a' appears 3 times
"""
# text = input('Enter your string: ')
# target = input('enter your target: ')
# count = 0
# for ch in text:
#     if ch == 'a':
#         count +=1
#         print(ch)
# print(count)





"""
# Q8. Sum of Digits... of Multiples of 7
#
# Take an integer N as input and calculate the sum of all
# numbers from 1 to N that are divisible by 7.
#
# Example:
# Input: 30
# Output: 70
# (Explanation: 7 + 14 + 21 + 28 = 70)
"""
# N = int(input('Enter your number'))
# sum = 0
# for i in range(1, N+1):
#     if i%7==0:
#         sum = sum + i
# print(sum)

"""
# Q9. Count Uppercase and Lowercase Letters
#
# Take a string as input and count how many uppercase letters
# and how many lowercase letters are present in it.
# Ignore spaces, digits and special characters. 
# (Do not use isupper() / islower() or any string functions)
#
# Example:
# Input: "Hello World 2026!"
# Output:
# Uppercase letters: 2  (H, W)
# Lowercase letters: 8  (e, l, l, o, o, r, l, d)
"""

# text = input('Enter your input')
# lower_count = 0
# upper_count = 0

# for i in text:
    
#   if 'a'<= i  and i<='z':
#       lower_count += 1
#   elif 'A'<= i <= 'Z':
#       upper_count +=1
# print(lower_count)
# print(upper_count)






"""
# Q11. Count Consonants in a String
#
# Take a string as input and count how many consonants are present.
# Count only alphabets (a-z, A-Z) that are NOT vowels.
# Ignore spaces, digits and special characters.
#
# Example:
# Input: "Python 3!"
# Output:
# Total consonants: 5  (P, y, t, h, n)
"""
# text = input('Enter your input')
# count = 0
# for ch in text:
#     if ch not in 'aeiouAEIOU':
#         count +=1
# print(count)

"""
# Q13. Count Digits in a String
#
# Take a string as input and count how many digit characters (0-9)
# are present in it.
# Ignore letters, spaces and special characters.
# (Do not use isdigit() or any string functions)
#
# Example:
# Input: "Room 405, Floor 12"
# Output:
# Total digits: 5  (4, 0, 5, 1, 2)
"""


# text = input('werfgthyj')
# count = 0
# small_count =0
# for ch in text:
#     if '0'<= ch and ch<='9':
#         count = count + 1
    
#     elif 'a'<=ch and ch<='z':
#         small_count += 1
#print(count)
#print(small_count)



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