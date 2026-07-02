import random 
letters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n',
         'o','p','q','r','s','t','u','v','w','x','y','z','A','B',
         'C','D','E','F','F','G','H','I','J','K','L','M','N','O',
         'P','Q','R','S','T','U','V','W','X','Y','Z']
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=['@','#','$','%','&','*','!','+']
print("welcome, generate a password")
n_letters=int(input(" letters in a password"))
n_numbers=int(input("numbers in a password"))
n_symbols=int(input("symobols in a password"))
password_list=[]
for i in range(n_letters):
    char=random.choice(letters)
    password_list+=char
for i in range(n_numbers):
    char=random.choice(numbers)
    password_list+=char
for i in range(n_symbols):
    char=random.choice(symbols)
    password_list+=char
random.shuffle(password_list)
password=""
for char in password_list:
    password+=char
total=len(password)
if total>=8:
    print(password)
else:
    print("password must be 8 characters")
choice="y"
while choice=="y":
    n_letters=int(input(" letters in a password"))
    n_numbers=int(input("numbers in a password"))
    n_symbols=int(input("symbols in a password"))
    total=n_letters + n_numbers + n_symbols
    if total<8:
          print("password must be 8 chararcters")
    else:
      password_list=[]
      for i in range(n_letters):
          password_list.append(random.choice(letters))
      for i in range(n_numbers): 
        password_list.append(random.choice(numbers))
      for i in range(n_symbols):
          password_list.append(random.choice(symbols))
      random.shuffle(password_list)
      password = "".join(password_list)
      print("Generated Password:", password)
      choice = input("Generate another password? (y/n): ").lower()
if total>=12:
      print("password strenght:strong password")
elif total<=11:
    print("password strenght:medium password")
else:
    print("password strenght:weak password")
print("Thank you for using Password Generator!")