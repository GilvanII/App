usuarios = [["jp@gmail.com", "123", "adm", "Jp"]]
produtos = []
compras = [] 
agendamentos = []

id_produto_auto = 1
usuario_logado = ""
perfil_logado = ""

while True:
    print("\n=========== MENU PRINCIPAL ===========")
    print("1 - Login")
    print("2 - Cadastrar usuário")
    print("3 - Sair")
    op = int(input("Opção: "))
    print("")

    if op == 1:
        email = input("Email: ")
        senha = input("Senha: ")
        achou = False

        for u in usuarios:
            if u[0] == email and u[1] == senha:
                usuario_logado = email
                perfil_logado = u[2]
                achou = True
                break
        
        if not achou:
            print("Usuário ou senha incorretos !")
        else:
            print("Login realizado com sucesso.")

            if perfil_logado == "adm":
                while True:
                    print("\n==== MENU ADM ====")
                    print("1 - Cadastrar produto/serviço")
                    print("2 - Listar")
                    print("3 - Atualizar")
                    print("4 - Remover")
                    print("5 - Logout")
                    op = int(input("Opção: "))
                    print("")

                    if op == 1:
                        descricao = input("Descrição: ")
                        tipo = input("Tipo (produto/servico): ")
                        valor = float(input("Valor: "))

                        if tipo == "produto":
                            estoque = int(input("Estoque: "))
                            horarios = ""
                        else:
                            horarios = input("Horário: ")
                            estoque = 0

                        produtos.append([id_produto_auto, descricao, tipo, valor, estoque, horarios])
                        id_produto_auto += 1
                        print("Cadastro feito com sucesso.")

                    elif op == 2:
                        print("\n--- Produtos e Serviços ---")
                        for p in produtos:
                            print(p)

                    elif op == 3:
                        pid = int(input("ID para atualizar: "))
                        for p in produtos:
                            if p[0] == pid:
                                print("Deixe vazio para manter o mesmo valor")
                                desc = input("Nova descrição: ")
                                if desc != "": p[1] = desc
                                v = input("Novo valor: ")
                                if v != "": p[3] = float(v)
                                if p[2] == "produto":
                                    e = input("Novo estoque: ")
                                    if e != "": p[4] = int(e)
                                else:
                                    h = input("Novos horários: ")
                                    if h != "": p[5] = h
                                print("Atualizado com sucesso.")
                                break

                    elif op == 4:
                        pid = int(input("ID para remover: "))
                        for p in produtos:
                            if p[0] == pid:
                                produtos.remove(p)
                                print("Removido com sucesso.")
                                break

                    elif op == 5:
                        break

            else:
                while True:
                    print("\n==== MENU CLIENTE ====")
                    print("1 - Comprar produto")
                    print("2 - Agendar serviço")
                    print("3 - Ver histórico")
                    print("4 - Logout")
                    op = int(input("Opção: "))
                    print("")

                    if op == 1:
                        print("\n--- Produtos ---")
                        for p in produtos:
                            if p[2] == "produto" and p[4] > 0:
                                print(p)

                        pid = int(input("ID do produto: "))
                        qtd = int(input("Quantidade: "))

                        for p in produtos:
                            if p[0] == pid and p[2] == "produto" and p[4] >= qtd:
                                total = p[3] * qtd
                                p[4] -= qtd
                                compras.append([usuario_logado, pid, qtd, total])
                                print(f"Compra feita. Total R$ {total}")
                                break

                    elif op == 2:
                        print("\n--- Serviços ---")
                        for p in produtos:
                            if p[2] == "servico":
                                print(p)

                        pid = int(input("ID do serviço: "))
                        horario = input("Horário: ")
                        agendamentos.append([usuario_logado, pid, horario])
                        print("Agendamento concluído com sucesso.")

                    elif op == 3:
                        print("\n--- Compras ---")
                        for c in compras:
                            if c[0] == usuario_logado:
                                print(c)

                        print("\n--- Agendamentos ---")
                        for a in agendamentos:
                            if a[0] == usuario_logado:
                                print(a)

                    elif op == 4:
                        break

    elif op == 2:
        login = input("Email: ")
        senha = input("Senha: ")
        nome = input("Nome: ")
        perfil = input("Perfil (adm/cliente): ")
        usuarios.append([login, senha, perfil, nome])
        print("Usuário cadastrado com sucesso.")

    elif op == 3:
        print("Saindo...")
        break
