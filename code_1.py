# print("Hey Buddy") #string- anything that is in double quotes .
# print("Whats up?")

# print("Hey Buddy","Whats up?") #to print multiple strings in a single line. It will print the strings with a space in between by default , separated by the comma.


# VARIABLES:
# name = "Roman"
# age = 25 #here the value "Roman" is assingned to the variable name.
# print(name)
# print(age)
# print(type(age))
#data types: int, float, string, boolean 

#INPUT FUNCTION:
# name = input("Enter your name: ")
# # print("Hey",name)

# print("Hey" + name ) #concatination = addition of two strings
# print("Hey" + " " + name )


#COMMENT
#comment

#Practice q
# name1 = input("Enter your First name: ")
# # name2 = input("Enter your Second name: ")
# age = 53
# height = 1.85
# # print(name1 + name2)
# TonyStark = input("Enter name: ")


# TYPE CONVERSION & TYPE CASTING
# age = input("Enter your age: ") #everything by defult we input by input function converted into string.
# print(age,type(age))

# age = input("Enter your age: ")
# new_age = int(age) + 1
# print(new_age)
# print(float(new_age)) 
# print(bool(new_age))     #this conversion is called type casting , done by ourself.

# print(3 + 3.33) ---#implicit #type conversion automatic by system
# print(8 + int(3.33)) ----#explicit #type casting by us.

#MULTIPLICATION PROGRAM, a , b = product
# a = int(input("Enter a: "))
# b = int(input("Enter b: "))

# product = a * b

# print("product: ", product)

#STRING OPERATIONS:
# name = "Captain America"
# grade = 'A'

# print(name.upper())
# print(name.lower())
# print(name)

# #find
# print(name.find("ica")) #index = position
# print(name.find("C")) #0
# print(name.find("T")) #invalid = -1

#replace
# print(name.replace("America","Marvel"))


#check for presence 
# print('C' in name) #true , # in is a keyword checks presence.


#practice 2
# a = float(input("Price of product_1: "))
# b = float(input("Price of product_2: "))
# c = float(input("Price of product_3: "))
# name = input("Enter a superhero name: ")
# superhero_name = input("Enter a superhero name: ")
# starts_with_s = superhero_name.lower().startswith("s")
# print("Does the name start with S or s?", starts_with_s)

# sum = a + b + c
# avg  = (a + b + c)/2
# print("sum: ", sum)
# print("avg : ", avg )



#ARITHMETIC OPERATIONS
# print(4+5)
# print(5-2)
# print(5*4)
# print(5/5)
# print(5//3)
# print(5 % 2) #modulo - remainder
# print(5**2)


#ASSIGNMENT OPERATOR
# x = 1
# #x = x+5 #6
# x += 5
# print(x)

x = 2
#x = x*5 #10
x *= 5
print(x)