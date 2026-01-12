#Simple Calculator
def get_value(msg):
    value = input(msg)
    if "." in value:
        return float(value)
    else:
        return int(value)
    
#Input two numbers
num1=get_value("Enter first number: ")
num2=get_value("Enter second number: ")

#Choose operation
print("Choose operation:")
print("+  Addition")
print("-  Subtraction")
print("*  Multiplication")
print("/  Division")

operation = input("Enter operation (+, -, *, /): ")

# Perform calculation
if operation == "+":
     result = print("The sum of ",num1,"and",num2,"is",num1+num2)
elif operation == "-":
     result = print("The difference of ",num1,"and",num2,"is",num1-num2)
elif operation == "*":
     result = print("The multiplication of ",num1,"and",num2,"is",num1*num2)
elif operation == "/":
     if num2 != 0:
         result = print("The sum of ",num1,"and",num2,"is",num1/num2)
     else:
         result = "Error! Division by zero."
else:
    result = "Invalid operation"

# Display result
