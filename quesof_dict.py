# d1={10:200,20:400,30:600}
# d2={40:800,50:1000,60:1200}

# d1.update(d2)
# print(d1)

# for i in d2:
#     d1[i]=d2[i] #creating new key value pair in d1 from d2
# print(d1)


# d1={10:200,20:400,30:600}

# sum=0
# for i in d1:
#     sum = sum+ d1[i]
# print(f"the sum of all values in the dictionary is {sum}")    


# a=[1,1,1,2,2,3,3,4,4,5,5]

# d={}

# for i in a:
#         if i in d.keys():
#             d[i]=d[i]+1 #if the key is already present in the dictionary then we will increment the value of that key by 1  
#         else:
#             d[i]=1 # if the key is not present in the dictionary then we will create a new key value pair in the dictionary with the value 1 and it will look like this {1:1,2:1,3:1,4:1,5:1} and when we will encounter the same key again then we will increment the value of that key by 1 and it will look like this {1:2,2:2,3:2,4:2,5:2} and when we will encounter the same key again then we will increment the value of that key by 1 and it will look like this {1:3,2:2,3:2,4:2,5:2} and when we will encounter the same key again then we will increment the value of that key by 1 and it will look like this {1:3,2:3,3:2,4:2,5:2} and when we will encounter the same key again then we will increment the value of that key by 1 and it will look like this {1:3,2:3,3:3,4:2,5:2} and when we will encounter the same key again then we will increment the value of that key by 1 and it will look like this {1:3,2:3,3:3,4:3,5:2} and when we will encounter the same key again then we will increment the value of that key by 1 and it will look like this {1:3,2:3,3:3,4:3,5:3} and when we will encounter the same key again then we will increment the value of that key by 1 and it will look like this {1:3,2:3,3:3,4:4,5:3} and when we will encounter the same key again then we will increment the value of that key by 1 and it will look like this {1:3,2:3,3:3,4:4,5:4} and when we will encounter the same key again then we will increment the value of that key by 1 and it will look like this {1:3,2:3,3:3,4:4,5:5}
# print(d) 


# d1={10:200,20:400,30:600,40:700}
# d2={40:800,50:1000,60:1200}

# for i in d2:
#     if i in d1.keys():
#         d1[i]=d1[i]+d2[i] #if the key is already present in the dictionary then we will increment the value of that key by the value of that key in d2
#     else:
#         d1[i]=d2[i]

# print(d1)        