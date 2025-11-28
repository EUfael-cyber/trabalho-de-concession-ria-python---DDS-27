print("SEJA BEM VINDO A MINHA CONSECIONARIA A Rota 7 Veículos ")
preco_carro = {
          "Argo": 72000.0,
          "Tracker": 140000.0,
          "HB20": 78000.0,
          "Compass": 165000.0,
          "Yaris": 112000.0,
          "Civic": 155000.0,
          "Sandero": 62000.0,
          "Fiesta": 58000.0,
          "Sentra": 118000.0,
          "EcoSport": 88000.0,
          "Captur": 105000.0,
}

carros_aluguel=[
                    "Hyundai Creta",
                    "Toyota Corolla",
                    "Honda HR-V",
                    "Nissan Kicks",
                    "Fiat Pulse",
                    "Citroën C4 Cactus",
                    "Jeep Compass",
                    "Chevrolet Tracker",
                    "Volkswagen Gol",
                    "Peugeot 208"
]


carros_venda = [
     ("Argo", "Fiat"),
     ("Tracker", "Chevrolet"),
     ("HB20", "Hyundai"),
     ("Compass", "Jeep"),
     ("Yaris", "Toyota"),
     ("Civic", "Honda"),
     ("Sandero", "Renault"),
     ("Fiesta", "Ford"),
     ("Sentra", "Nissan"),
     ("EcoSport", "Ford"),
     ("Captur", "Renault")


]





print("* Por gentileza, prencha as informções a seguir para darmos inicio ao atendimento!\n")
cliente = {
            "nome" : input("Digite seu nome: ").title(), 
            "celular" : input("Número para contato: "),
            "saldo" : float(input("Digite seu saldo inicial R$: ")) 
}     

print("-"*120)
print("==== DADOS DO CLIENTE ====\n")
print(f"Nome: {cliente['nome']}. \nNúmero de Celular: {cliente['celular']}. \nSaldo: R${cliente['saldo']} reais.") 
print("-"*120)




def menu():
    print("\n----ESCOLHA UMA DAS OPÇÕES----\n")
    print("1- VENDER VEÍCULO.\n")
    print("2- ALUGAR VEÍCULO.\n")
    print("3- COMPRAR VEÍCULO.\n")
    print("4- CONSULTAR SALDO.\n")
    print("01- SAIR.\n")
    


def vender_veiculo():
    print("="*90)
    print("\n==== CARROS CADASTRADOS PARA O CLIENTE VENDER ====\n")
    print(carros_venda)
    print("="*90)
    print("\n===== VENDA DE VEÍCULO PARA Rota 7 Veículos ====\n")
    
    modelo = input("Digite o Modelo do seu carro: ").strip().title()
    marca = input("Digite a Marca do seu carro: ").strip().title()
    
    print("-"*90)

    if modelo not in preco_carro:
       print(f"Este veículo {marca} {modelo} não foi encontrado! Venda não realizada.")
       return
    tabela_fipe = preco_carro[modelo]
    proposta_loja = tabela_fipe * 0.88
    print(f"O valor da TABELA FIPE é R${tabela_fipe:.2f} reais.") 
    print(f"A Proposta da Rota 7 Veículos é R${proposta_loja:.2f} reais.")
    escolha = input("Você aceita a Proposta da Loja? (sim/não): ").lower().strip()
    if escolha == "sim":
       cliente["saldo"] += proposta_loja
       carros_venda.append((modelo, marca))
       print(F"Venda do veículo {marca} {modelo} realizada com sucesso!")
    else:
        print("Venda cancelada!")

   



def alugar_veiculo():
    print("\n===== ALUGAR VEÍCULO ====")
    if not carros_aluguel:
         print("Veículo não encontrado. Tente novamente!")
         return 
    print("\n==== Veculos disponiveis para aluguel ====")
    for i, carro in enumerate(carros_aluguel):
            print(f"{i+1} - {carro}")
    escolha = int(input("Digite o número do carro desejado: ")) - 1
    if escolha < 0 or escolha >= len(carros_aluguel):
        print("Veículo não encontrado. Tente novamente!")
        return 
    dias_aluguel = int(input("Digite a quantidade de dias desejado para aluguel: "))
    valor_aluguel = dias_aluguel * 77
    print(f"O valor total do aluguel ficou por: R${valor_aluguel:.2f}")
    if cliente["saldo"] < valor_aluguel:
        print("Saldo insuficiente.")
        return
    confirmar = input("Confirmar aluguel? (sim/não): ").lower()
    if confirmar == "sim":
        cliente["saldo"] -= valor_aluguel
        carro = carros_aluguel.pop(escolha)
        print(f"Você alugou o veículo '{carro}'.")
    else:
     print("Aluguel cancelado!")     



def comprar_veiculo():
    print("\n==== COMPRAR VEÍCULO ====")
    if not carros_venda:
        print("Veículo digitado não disponivel para venda. Tente novamente!")
        return
    print("\n==== Veículos disponiveis para venda ====")
    for i, carro in enumerate(carros_venda):
           print(f"{i+1} - {carro[0]} {carro[1]}")
    escolha = int(input("Digite o numero do carro desejado: ")) - 1
    if escolha < 0 or escolha >= len(carros_venda):
       print("Opção inválida!")
       return
    modelo  = carros_venda[escolha][0]
   
    valor_fipe = preco_carro.get( modelo, 0)

    if valor_fipe == 0:
             print(f"Erro: Veiculo não encontrado.")
             return
    valor_total_veiculo = valor_fipe * 1.25   
    print(f"VAlor do veículo ficou por: R$ {valor_total_veiculo}")
    if cliente['saldo'] < valor_total_veiculo:
         print("Saldo insuficiente!")
         return
    confirmar = input(f"Deseja finalizar a compra do veiculo? (sim,não) ").lower()
    if confirmar == 'sim':
         cliente['saldo'] -= valor_total_veiculo
         carro = carros_venda.pop(escolha)
         print(f"Compra realizada com sucesso.")
    else:
         print("Compra cancelada!")



while True:
     menu()
     opcao = input("Escolha a opção desejada digitando o número correspondente: ")
     match opcao:
          case "1":
              vender_veiculo()
          case "2":
               alugar_veiculo()
          case "3":
               comprar_veiculo()
          case "4":
               print(f"\nSeu saldo atual é: R$ {cliente['saldo']:.2f} reais.")
          case "01":
               print("Obrigado pela sua presença em nossa concecionaria! Volte logo ! ")
               break
          case _:
               print("Opçao invalida! Tente novamente.")
               

#Obrigado Pietra, por fazer parte do meu aprendizado em programação, nunca vou esquecer de vc. Espero que vc faça uma viajem muito calma e que Deus te abençoe sempre 
   