def add(a,b):
    return a+b #return the sum of a and b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return "error:division by zero"
    else:
        return a/b
def power(a,b):
    return(round(a**b,2)) #Round the square to 2 decimal places
def remainder(a,b):
    return(round(a%b,2))  #round the remainder to 2 decimal places
  
while True:    
    num1=float(input("Enter first number:"))
    num2=float(input("Enter second number:"))
    operation=input("Enter operation(+,-,*,/):")
    if operation=="+":
        result= add(num1,num2)
    elif operation=="-":
        result=subtract(num1,num2)
    elif operation=="*":
        result=multiply(num1,num2)  
    elif operation=="/"and num2!=0:
        result=divide(num1,num2)
    else:
        result="error:invalid operation or division by zero" 

    print(result)
    calculate_again=input("Do you want to calculate again? (yes/no):")
    if calculate_again.lower()!="yes":
        break

