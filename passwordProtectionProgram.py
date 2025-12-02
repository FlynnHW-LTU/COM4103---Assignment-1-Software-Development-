attempts = 3
password = "password123"
while attempts > 0:
    attempt = input("Input password: ")
    if attempt == password:
        print("Password Successful.")
        break
    else:
        attempts -= 1
        print(f"Please try again. You have {attempts} attempts left.")