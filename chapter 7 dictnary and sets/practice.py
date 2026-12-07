# 1. Write a program to create a dictionary of Hindi words with values as their English
# translation. Provide user with an option to look it up!

# dict = {
#     "cat": "billi",
#     "dog": "kutta",
#     "elephant": "hathi"
# }

# word = input("Enter the word: ")
# print(dict[word]) 

#2. Write a program to input eight numbers from the user and display all the unique numbers
# (once).

# s = set()

# n = input("Enter number: ")
# s.add(int(n))
# n = input("Enter number: ")
# s.add(int(n))
# n = input("Enter number: ")
# s.add(int(n))
# n = input("Enter number: ")
# s.add(int(n))
# n = input("Enter number: ")
# s.add(int(n))
# n = input("Enter number: ")
# s.add(int(n))
# n = input("Enter number: ")
# s.add(int(n))
# n = input("Enter number: ")
# s.add(int(n))

# print(s)

# 3. Can we have a set with 18 (int) and '18' (str) as a value in it?

# s = {18,"18"}
# print(s)

# 4. What will be the length of following set s:
# s = set()
# s.add(20)
# s.add(20.0)
# s.add('20') # length of s after these operations?

# s = set()
# s.add(20)
# s.add(20.0)
# s.add('20') 

# print(len(s))

# 6. Create an empty dictionary. Allow 4 friends to enter their favorite language as value and
# use key as their names. Assume that the names are unique.

# dict = {}

# name = (input("Enter your Name: "))
# lang = (input("Enter language name: "))

# dict.update({name: lang})
# name = (input("Enter your Name: "))
# lang = (input("Enter language name: "))

# dict.update({name: lang})
# name = (input("Enter your Name: "))
# lang = (input("Enter language name: "))

# dict.update({name: lang})
# name = (input("Enter your Name: "))
# lang = (input("Enter language name: "))

# dict.update({name: lang})

# print(dict)

# 9. Can you change the values inside a list which is contained in set S?
# s = {8, 7, 12, "Harry", [1,2]}

s = {8, 7, 12, "Harry", [1,2]}
# s.update([1,2],[3,4])
print(s) # no we cant change list in sets


