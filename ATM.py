def cheack_balance(balance):
    print("your current balance is:",balance)
    
def withdraw(balance):
    amount = int(input("Enter amount to withdraw:"))
    if amount <= balance:
      balance = balance - amount
      print("please collect your case")
      
    else:
        print("no ableable balace")
    return balance
    
def deposit(balance):
    amount = int(input("Enter amount to deposit:"))
    balance = balance + amount
    print("Amount deposited successfully")
    return balance
    
def main():
    
    balace = 10000
    
    
    
    while True:
        print("\n  ATM MENU  ")
        print("1. check balance")
        print("2. withdraw money")
        print("3. deposit money")
        print("4. Exit")
    
        choice = int(input("Enter your choice:"))
    
        if choice == 1:
            check_balance(balance)
        
        elif choice == 2:
            balance = withdraw(balance)
        
        elif choice == 3:
            balance = deposit(balance)
        
        elif choice == 4:
            print("thank you for using ATM")
            break
        else:
            print("please select your valid choice")