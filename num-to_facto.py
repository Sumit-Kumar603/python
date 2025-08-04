def find_number_from_factorial(fact_value):
    i = 1
    while True:
        i += 1
        fact_value //= i
        if fact_value == 1:
            return i
        elif fact_value < 1:
            return None

# Paste your full number here (as a string if it's large):
fact_str = int(input("Enter your factorial :"))
fact_value = int(fact_str)

result = find_number_from_factorial(fact_value)

if result:
    print(f"This is the factorial of {result}.")
else:
    print("This number is not a factorial of any integer.")
