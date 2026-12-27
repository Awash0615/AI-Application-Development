counter = 3
password = "password123"


while counter > 0:
    attempt = input("Enter password: ")
    if attempt == password:
        print("Login Successful")
        break
    else:
        print(f"Incorrect password. You have {counter-1} tries left")
    counter -= 1
    
if counter == 0:
    print("Account temporarily locked")
    
