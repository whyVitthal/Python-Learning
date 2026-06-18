# import random

# num = random.randint(1,100)

# tries=0
# while True:
#     guess = int(input("enter your guess:"))

#     if num==guess:
#         tries=tries+1
#         print(f"your guess is right in {tries} tries")
#         break
#     elif guess>num:
#         tries=tries+1
#         print("too high")
#     elif guess<num:
#         tries=tries+1
#         print("too low")          
#     else:
#         tries=tries+1
#         print("you lose")  
# 


# flow:
# # while True
#     ↓
# guess lo
#     ↓
# sahi hai?
#     ↓
# No
#     ↓
# phir se upar

# while True
#     ↓
# guess lo
#     ↓
# sahi hai?
#     ↓
# No
#     ↓
# phir se upar

# while True
#     ↓
# guess lo
#     ↓
# sahi hai?
#     ↓
# Yes
#     ↓
# break
#     ↓
# loop khatam  