a = 22

# def func2(b):
#     c = a+b
#     print(c)
# result = func2(10)

# def func3():
#     global a #bad practice to use global variable in function
#     a = 12
#     print(a)

# func3() 


#closure ka example
# def f1():
#     a = 10
#     def f2():
#         print(a)
#     return f2
# myResult = f1()
# print(myResult())

# def demo():
#     print("A")
#     return 10
#     print("B")

# x = demo()
# print(x)

def chaicoder(num):
    def actual(x):
        return x**num
    return actual

f = chaicoder(2) #f is a function which is returned by chaicoder and it takes one argument x and returns x**2
g = chaicoder(3) #g is a function which is returned by chaicoder and it takes one argument x and returns x**3

print(f(3))
print(g(3))   
print(f)
print(g)

#basically ye closure ka example hai jisme humne ek function ke andar ek aur function banaya hai aur usko return kiya hai. Jab hum chaicoder(2) call karte hain to wo f2 function ko return karta hai jo ki x**num ko return karta hai.esa isliye because vo arguement me num 2 hai. Aur jab hum f(3) call karte hain to wo 3**2 ko return karta hai. Similarly, jab hum g(3) call karte hain to wo 3**3 ko return karta hai. 