usuarios = ["migangel", "mac0575", "mibertolo"]

user = input("Digite  seu login: ")

for i in range (len (usuarios)):
    if user == usuarios[i]:
        print("Login efetuado.")
        break
else:
    print("Usuário não encontrado.")
