def show_balance():

    print(f"Your Balance is {balance}")
def deposit():
    amount=float(input("Enter amount to be deposited:"))
    if amount <0:

        print("This is a Invalid amount")
        return 0
    else:
        
        return amount
    
def withdrawal():
    amount=float(input("Enter amount to be withdrawn:"))
    if amount > balance :
        print("Insufficient Balance")
        return 0
    elif amount<0:
        print("This is a Invalid amount")
        return 0
    else:
        return amount
    
    


def main():
    balance=0
    is_running=True
    while is_running:
        print("Banking Program:")
        print("1.Show balance")
        print("2.Deposit")
        print("3.Withdrawal")
        print("4.Exit")

        choice=input("Enter your choice (1-4):")
        if choice=="1":
            show_balance()
        elif choice=="2":
            balance +=deposit()
            
        elif choice=="3":
            balance -=withdrawal()
            
        elif choice=="4":
            is_running=False
            print("Thankyou Have a Great Day")
        else:
            print("This is a Invalid choice")

if __name__=='__main__':
    main()
    
    



