a = int(input("enter the 1st number "))
b = int(input("enter the 2nd number "))

op = input("enter operation (+ - * / %) ")

if op == '+':
    print("result =", a+b)
    
elif op == '-':
    print("result =", a-b)
        
elif op == '*':
    print("result =", a*b)
        
elif op == '%':
    print("result =", a%b)
        
elif op == '/':
    print("result =", a/b)
        
else:
    print("invalid operation")