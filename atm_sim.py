balance = 10000
pincode =1234

user_pin = int(input("Enter your pin: "))

if user_pin == pincode:
    print("Access Granted!")
    while True:
        print(f"Current balance: {balance}")
        withdrawal_amount = int(input("Enter Amount to draw (0 to exit): "))

        if withdrawal_amount == 0:
            print("Exiting....")
            break
        elif withdrawal_amount > balance:
            print("Insufficient amount!")
        else:
            balance = balance - withdrawal_amount
            print("Success!")        
else:
    print("Access Denied.")  