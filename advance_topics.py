# class Animal:
#     @property
#     def show(self):
#         print("I am an animal")

# obj= Animal()
# obj.show       

# def decorate(func):
#     def wrappper(*args,**kwargs):
#         print("Before function execution")
#         func(*args,**kwargs)
#         print("After function execution")
#     return wrappper    


# @decorate
# def Hello(a,b,e):
#     print(f"addition of two numbers is:{a+b+e}")

# Hello(5,7,38)    

# def addition(*args):
#     sum=0
#     for i in args:
#         sum = sum + i
#     print(f"addition of numbers is:{sum}")
    

# addition(5,7,8,9,10)    

# def information(**kwargs):
#     for i in kwargs:
#         print(f"{i} is: {kwargs[i]}")


# information(name="Alice", age=30)  

# l=[ i for i in range(1,11) if i%2==0]
# print(l)

# l={ i : i**2 for i in range(1,11) }
# print(l)

# num = lambda a  : "even" if a%2==0 else "odd"
# print(num(5))

# a = [1,2,3,4,5]

# res = map(lambda x : x**2 , a)
# print(list(res))

# a = [1,2,3,4,5]

# def double(a):
#     return a**2

# res=map(double,a)
# print(list(res))

# def even(a):
#     if a%2==0:
#         return True
#     else:
#         return False
# a = [1,2,3,4,5,6,7,8,9,10]

# res=filter(even,a)
# print(list(res))