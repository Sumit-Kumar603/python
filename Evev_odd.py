Num = int(input("Enter any no. to check even or odd :"))
if Num %2 == 0 :
    print("even") 
else:
    print("odd")    


#     # WAP TO CHECK GREATEST OF THREE NUMBER

num1 = (input(" Enter first number  :"))
num2 = (input(" Enter second number :"))
num3 = (input(" Enter third number  :"))

if num1>= num2 and num1 >= num3 :
    print(" num1 is greater"+ num1)

elif num2 >= num1 and num2 >= num3 :  
    print(" num2 is greater"+ num2)

else:
    print(" num3 is greater"+":"+ num3)  




    #code for write table

numfor_table = int(input("Enter any number to write it's table :"))

for i in range(1,11):
    print(numfor_table * i)
    i += i

for j in range(100,0):
    print(j)
    j -= j


