def celsius_to_fahrenheit(celsius):
    return(celsius * 9/5) + 32
    
def fahrenheit_to_celsius(fahrenheit):
    return(fahrenheit - 32) * 5/9
    
def main():
    print("celsius to fahrenheit")
    print("fahrenheit to celsius")
    
    choice = int(input("Enter your choice"))
    
    if choice == 1:
        celsius = int(input("Enter the tempreture in celsius"))
        print("fahrenheit = ",celsius_to_fahrenheit(celsius))
        
    elif choice == 2:
        fahrenheit = int(input("Enter the tempreture in fahrenheit"))
        print("celsius = ",fahrenheit_to_celsius(fahrenheit))
        
    else :
        print("invalid choice")