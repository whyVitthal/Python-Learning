# p=open(r'basics.py')
# print(p.read())

r = open("superman.txt" , 'w') #it will create a new file if the file is not present in the directory and if the file is present in the directory then it will overwrite the content of the file)
r.write("hello this is vitthal") #it will write the content in the file and it will return the number of characters written in the file
r.close() #it will close the file and it is a good practice to close the file after writing or reading the file