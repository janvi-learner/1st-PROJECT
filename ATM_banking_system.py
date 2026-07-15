PIN = int(input("Enter a 4-digit PIN"))
pin = 1234
if PIN == pin:
    print("====ATM MENU====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
else:
    print("Incorrect pin")

Balance = 10000
choice = int(input("Enter your choice"))
if choice == 1:
    print("Balance is", Balance)
elif choice == 2:
    amount = int(input("Enter deposit amount"))
    Balance = Balance + amount
    print("Deposited successfully,New balance is " , Balance)
    
elif choice == 3:
    withdraw = int (input("Enter withdrawal amount : "))
    if withdraw <= Balance:
        Balance = Balance - Withdraw
        print("Withdrawn,New balance is " , Balance)
    else:
        print("Insufficient Balance")

elif choice == 4:
    print("Thanks for coming")

else:
    print("Inappropriate choice")
    





    