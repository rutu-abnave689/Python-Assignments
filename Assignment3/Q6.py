from sys import getsizeof   #sys is built-in module 

value = input("Enter a value : ")

print(type(value))

print(id(value))

print(getsizeof(value))


#output --->
#Enter a value : Python
#<class 'str'>
#2260428991408
#47
