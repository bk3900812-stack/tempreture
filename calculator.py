def add(a,b):
    return a+b
    
def subtract(a,b):
    return a-b
    
def multiply(a,b):
    return a*b
    
def divide(a,b):
    return a/b
    
def madulus(a,b):
    return a%b
    
def main():
    
    a = int(input("enter the 1st number "))
    b = int(input("enter the 2nd number "))

    op = input("enter operation (+ - * / %) ")

    if op == '+':
        print("result =", add(a, b))
    
    elif op == '-':
        print("result =", subtract(a, b))
        
    elif op == '*':
        print("result =", multiply(a, b))
        
    elif op == '%':
        print("result =", divide(a, b))
        
    elif op == '/':
        print("result =", madulus(a, b))
        
    else:
        print("invalid operation")
        
   
     
main()