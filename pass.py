import random
print("Welcome to the Password Generator")
letters = ["A","B","C","D","E","F","G","H","I","J"]
numbers = ["0","1","2","3","4","5","6","7","8","9"]
symbols = ["!","@","#","$","%","^","&","*"]

input1 = int(input("how many letters would you like to generate?\n"))
input2 = int(input("how many numbers would you like to generate?\n"))
input3 = int(input("how many symbols would you like to generate?\n"))
password = []

for letter in range(0, input1):
    password.append(random.choice(letters))
for number in range(0, input2):
    password.append(random.choice(numbers))
for symbol in range(0, input3):
    password.append(random.choice(symbols))

random.shuffle(password)
password = "".join(password)
print(f"your new password is: {password}")