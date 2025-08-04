num = int(input("Enter any number to find factorial : "))
if num == 0 or num == 1 :
    print(f"The factorial of {num} is 1")
else:
    factorial = 1
    for i in range(1,num+1):
        factorial *= i


    print(f"The factorial of {num} is ",factorial)

 