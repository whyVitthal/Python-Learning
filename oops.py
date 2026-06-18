# class Factory:
#     a = 12 #attribute of class

#     def hello(self): #method of class
#         print("how are you?")
# # print("hello how are you ai am getting initialized")
# # print(Factory().a) 
# # Factory().hello()

# #object mtlb variable ke andar  class ko call krna 
# obj = Factory()
# print(obj.a)

# obj.hello()


# class Factory:
#     def __init__(self,materials , zips , pockets):
#         self.materials = materials
#         self.zips = zips
#         self.pockets = pockets

#     def show(self):
#       print(f"your material details are {self.materials} and zips are {self.zips} and pockets are {self.pockets}")

# reebok = Factory("leather" , 2 , 4)
# nike = Factory("canvas" , 1 , 2)

# # print(reebok.pockets)
# # print(nike.pockets)

# reebok.show()
# nike.show()


# class Animal :
#     a = 12 #class attribute
#     name = "ram" #class attribute
#     def __init__(self,age):
#         self.age = age #instance attribute

#     def show(self): #instance method
#         print(f"your age is {self.age}")
    
#     @classmethod #decorator
#     def hello(cls): #class method
#         print("hello how are you" , cls.name)

#     @staticmethod #decorator
#     def hey():
#         print("hey how are you")    

# ram = Animal(12)
# ram.show()   

# ram.hello()

# ram.hey()


# class Animal:
#     a = 12

#     @classmethod
#     def show(cls):
#         print(cls.a) #ya likh do Animal.a toh 12 output aaega but cls.a me current class ka print hoga which is dog class me 50 hai toh 50 print hoga aage use aaega inheritance me

# class Dog(Animal):
#     a = 50

# Dog.show()

# class Factorymumbai:
#      a = 12

#      def hello(self):
#             print("how are you?")

# class Factorydelhi(Factorymumbai):
#       pass

# obj = Factorydelhi()
# obj.hello()   

#example of single inheritance
# class Animal:
#      def __init__(self,name): #initialization of name attribute is done in constructor
#           self.name = name

#      def show(self): #show functinality is used to print the name of the animal
#             print(f"your animal name is {self.name}")
         
# class Human(Animal):
#      def __init__(self,name,age): #initialization of name and age attribute is done in constructor
#            super().__init__(name) #super() is used to call the constructor of the parent class Animal
#            self.age = age

#      def show(self):
#            print(f"your name is {self.name} and your age is {self.age}")      

# obj0 = Animal("jimmy")
# obj1 = Human("ram",24)
# obj0.show()
# obj1.show()


# class Animal:
#     name1="micky"


# class Human:
#     name2 = "charli"

# class Robots(Human,Animal):
#     name3 = "charli123"

# obj = Robots()
# print(obj.name3)

#isme show method ka use bhi krte h but maine sirf attribute ka use kiya hai show wale me phle tume show function bnaoge phe use call krke print karoge fir ye attribute ka use krke print karoge dono me difference ye h ki show method me humne function bna ke print kiya h aur attribute me humne direct print kiya h
# class Factory:
#     def __init__(self,material,zips):
#         self.material = material
#         self.zips = zips 
    

# class BhopalFactory(Factory):
#     def __init__(self, material, zips,color):
#         super().__init__(material, zips)
#         self.color = color
    
# class Punefactory(BhopalFactory):
#     def __init__(self, material, zips, color,pockets):
#         super().__init__(material, zips, color)
#         self.pockets = pockets

# obj = Punefactory("leather",2,"black",4)        
# print(obj.material)
# print(obj.zips)
# print(obj.color)
# print(obj.pockets)


#Duck Typing 
# class Animal:
#     def show(self):
#         print("i am an animal")

# class Human:
#     def show(self):
#         print("i am a human")

# obj1 = Animal()
# obj2 = Human()
# obj1.show()
# obj2.show()

# class Animal:
#     a = 12

# class Dog(Animal):
#     a = 50 #ye hat do toh 12 print hoga kyuki dog class me a ki value 50 hai toh 50 print hoga inheritance me ye use hota hai ki agar parent class me koi attribute hai aur child class me bhi same

#     def show(self):
#         print(self.a)

# obj = Dog()
# obj.show()

# class Factory:
#      __a = 12

#      def __show(self):
#           print("hello how are you?")

# class bhopalFactory(Factory):
#       a = 50
#       def show(self):
#         #    print(self.a)
#         print(super().__a) #private access modiefier hai , double underscore hta do tb access kr paoge 

# obj = bhopalFactory()
# obj.show()  




#hum jab object bnate h to parameters agar 3 hai to argumnets bhi 3 dete hai , but agar 3 function and 1 constructor function and baaki 2 abstract methods hai to hum object me sirf argument sirf init ka dalege baaki do ko alag se call kreeg object ke sath

# from abc import ABC , abstractmethod

# class Abstract(ABC):
#     @abstractmethod
#     def area(self , area):
#         self.area=area

#     def perimeter(self , perimeter):
#         self.perimeter=perimeter    


# class Square(Abstract):
#     def __init__(self , side):
#         self.side = side

#     def area(self , area):
#        print("area of square is called area of rectangle")

#     def perimeter(self , perimeter):
#         print("perimeter of square is called perimeter of rectangle")    


# class Circle(Abstract):
#     def __init__(self , radius ,):
#         self.radius = radius

#     def area(self , area):
#         print("area of circle is called area of disk")

#     def perimeter(self , perimeter):
#         print("perimeter of circle is called circumference")  

# obj1 = Square(4)
# obj2 = Circle(5)
# obj1.area(16)
# obj1.perimeter(16)
# obj2.area(78.5)
# obj2.perimeter(31.4)  


# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"your animal name is {self.name} and your animal age is {self.age}"
    
#     def __add__(self , other):
#         sum = 0
#         for i in other:
#             sum = sum + i.age #other me iterarte krege and usme i me age ki value hohi usko sum me add krte rahenge jab tk other me element hoga aur uske baad sum me apne age ki value bhi add krdenge aur return krdenge
#         return f"the sum of age of {self.age + sum}"


# obj1 = Animal("micky", 12)
# obj2 = Animal("charli", 24)
# obj3 = Animal("tommy", 36)
# print(obj1 + ( obj2 , obj3))