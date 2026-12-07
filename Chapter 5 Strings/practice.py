#1. Write a python program to display a user entered name followed by Good Afternoon 

# name = input("Enter your name: ")

# print(f"Good afternoon {name}")

# 2. Write a program to fill in a letter template given below with name and date
# letter = '''
# Dear <|Name|>,
# You are selected!
# <|Date|>
# '''

# latter = '''name
#             you are selected
#             date'''

# print(latter.replace("name", "Neeraj Salve").replace("date","6 nov 2026"))

# Write a program to detect double space in a string.

# name = "Neeraj salve"
# # print(name.find("  "))

# # 4. Replace the double space from problem 3 with single spaces

# print(name.replace("  "," "))
# print(name.find("  "))

# 5. Write a program to format the following letter using escape sequence characters.
# letter = "Dear Neeraj, this python course is nice. Thanks!"

latter = "Dear Neeraj,\n \t This is good python learning \n Keep going"

print(latter)