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


# #practice 2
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

# x = 2
# #x = x*5 #10
# x *= 5
# print(x)


#OPERATOR PRECEDENCE

# ans = (2 + 3) * 3 #higher predence- ()- paranthesis
# print(ans)


#COMPARISON OPERATORS
#used to compare two operators. give ans in true or false form
# < , > , =< , >= , == (equal to) , != (not equal to)
# print(2>3)
# print(2==2)


#LOGICAL OPERATORS
# or , and , not 

# print(3>5 or 3<4) #true because if any of the statement is true(correct) is always gives true
# print(5>2 and 4<4) #false because if any of the statement is false(wrong) is always gives false result.
# print(not 3>1) #false because it gives opposite of given statement.


#CONDITIONAL STATEMENTS

# age = 17
# #indentation --- proper spacing (tab)
# if age>=18:
#     print("you can drive")


# elif age<=17:
#     print("you can drive when police is not there")

# print("you can dance")# #out of block irrespective of the exporession

# marks = 59
# if 80<= marks:
#     print("A")
# elif 60<=marks and marks<80:
#     print("B")
# # elif 60> marks:
# #     print("C")
# else:             #else we write after every conditn checked by us , it is used for last case.
#     print("C")


#PRACTICE 3 
#CALCULATOR

# a = float(input("Enter value of a: "))
# b = float(input("Enter value of b: "))
# operator = (input("Enter the operation(+, -, /, **, %, *): "))
# if operator == 'a*b':
#        print(a*b)

# elif operator == '+':
#         print(a+b)
# elif operator == '-':
#         print(a-b)
# elif operator == '/':
#         print(a/b)
# elif operator == '%':
#         print(a%b)
# elif operator == '**':
#         print(a**b)
# else:
#         print("INVALID OPERATION")


#RANGE

# range(5) # [0, 1, 2, 3, 4]
# range(n) # 0 to n-1

# nums = range(5)
# print(nums)

#1 to 5
# range(1, 6)

# range(start=0, stop, step=0) #by default values

#LOOPS => repeat any task/work.

# counter = 1
# while counter <=5:
#     print("HULK")
#     counter += 1

# print("end of code")

# i = 1
# while i <=5:
#     print(i)
#     i += 1

# print("end of code")

i = 1
while i <=5:
    print(i)