import random 
password_length=int(input("enter the length of password: "))
characters="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+"
password=""

for i in range(password_length):
    password+=random.choice(characters)
print("Your generated password is: ",password)



