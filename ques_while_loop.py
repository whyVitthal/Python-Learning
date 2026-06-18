# a=1
# while a <=30:
#     print(a)
#     a=a+1/


# a= 226
# while a>0:
#     print(a%10) #remainder se last digit print hoga 6 print hoga aur 22 bachega usko print krege to 6print hoga nd ese number ke last digit ko print karte rahenge jab tak number 0 se bada hai
#     a=a//10 #floor divison se last wali digit ko remove kar dega 22 bachega bss phe uske baad 2 print hoga aur 0 bachega aur loop khatam ho jayega

# num=input("enter your number")
# print(num[::-1])

#rev dekhte hai
# a=int(input("enter your number"))
# rev=0
# while a>0:
#     rev=rev*10+a%10
#     a=a//10
# print(rev)

# a=int(input("enter your number"))
# copy = a #copy variable me a ki value store kar liya taki a ki value 0 ho jaye to bhi uska original value copy me rahe aur usse compare kar sake ki palindrome number hai ya nahi
# rev=0
# while a>0:
#     rev=rev*10+a%10
#     a=a//10 #while loop variable ko khatm kr deta h ek condition chlti hai to variable 0 ho jata hai to uske baad bhi copy me uska original value rahega aur usse compare kar sake ki palindrome number hai ya nahi
# if copy==rev:
#     print("palindrome number")
# else:
#     print("not a palindrome number")