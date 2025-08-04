num = int(input("Enter a number to find sum upto your choice :"))
sum = 0
for i in range(1,num+1):
    sum += i

print(f"Sum of natural number upto {num} :",sum)