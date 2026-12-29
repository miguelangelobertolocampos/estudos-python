login_certo= "admin"
senha_certa = "1234"

login = input("Login: ")
if login == login_certo:
    senha = input("Senha: ")
    if senha == senha_certa:
        print("Acesso concedido")
    else:
        print("Senha incorreta")
else:
    print("Usuário não encontrado")
