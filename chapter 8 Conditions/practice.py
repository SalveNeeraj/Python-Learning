# 1. Write a program to find the greatest of four numbers entered by the user.

# a = int(input("Enter number: "))
# b = int(input("Enter number: "))
# c = int(input("Enter number: "))
# d = int(input("Enter number: "))

# if(a>b and a>c and a>d):
#             print("a is greater")
# elif(b>c and b>d):
#                 print("b is greater")
# elif(c>d):
#       print("c is greater")
# else:
#       print("d is greater")

# 3. A spam comment is defined as a text containing following keywords: “Make a lot of
# money”, “buy now”, “subscribe this”, “click this”. Write a program to detect these spams.

# p1 = "Make a lot of money" 
# p2 = "buy now"
# p3 = "subscribe this"
# p4 = "click this"

# msg = input("Enter your msg: ")

# if(p1 in msg or p2 in msg or p3 in msg or p4 in msg):
#     print("Spam")
# else:
#     print("no spam") 

# 4. Write a program to find whether a given username contains less than 10 characters or not.

username = input("Enter your Username: ")

if(len(username)<10):
    print("Incorect ")
else:
    print("All good")
