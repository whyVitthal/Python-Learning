# l=[12,23,34,56,123,1,2,3,67,90,76]

# largest = l[0]
# index=0
# for i in range(len(l)):
#     if l[i]>largest:
#         largest=l[i]
#         index=i
# print("largest number is" , largest  , "and" , "index of largest no. is" ,index)     


# l=[12,16,13,19,17]

# largest=0
# sec_largest=0
# index1=0
# index2=0

# for i in range(len(l)):
#     if l[i] > largest:
#         sec_largest=largest
#         largest=l[i]
#         index1=i
#     elif l[i]>sec_largest:
#         sec_largest=l[i]
#         index2=i
# print(f"largest number is {largest} and second largest number is {sec_largest} and their indices are {index1} and {index2} respectively")


# l=[12,13,15,18,16]

# for i in range(len(l)-1):
#     if l[i]<l[i+1]:
#         continue
#     else:
#         print("list is not sorted")
#         break
# else:  #else part of for loop will execute only when loop is not breaked iska mtlab hai ki agar break nhi hua to else execute hoga and if break hua to else part execute nhi hoga
#     print("list is sorted") 