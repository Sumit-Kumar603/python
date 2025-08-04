num = (input("Enter a number to num series :"))
def febbo(num){
    return result
}
if(num==0):
    print(f"The fibonacci of {num} series is 0")
    
if(num==1):
    print(f"The fibonacci of {num} series is 1")
else:
    fabbN1 =febbo(num - 1)
    fabbN2 =febbo(num - 2)
    result = fabbN1 + fabbN2
    print(result)
febbo()
