# Lista principal
leituras = []

# Função do menu
def menu():
    print("\n==============================")
    print("   JOVI SAFEVISION SYSTEM")
    print("==============================")
    print("1 - Registrar iluminação")
    print("2 - Exibir relatório")
    print("3 - Verificar ambientes escuros")
    print("4 - Encerrar sistema")


# Loop principal
while True:

    menu()

    opcao = input("Escolha uma opção: ")

    # OPÇÃO 1
    if opcao == "1":

        try:
            valor = int(input("Digite o nível de iluminação (0 a 100): "))

            if valor >= 0 and valor <= 100:
                leituras.append(valor)
                print(f"Leitura {valor} registrada com sucesso!")

            else:
                print("Valor inválido! Digite um número entre 0 e 100.")

        except:
            print("Digite apenas números inteiros.")

    # OPÇÃO 2
    elif opcao == "2":

        if len(leituras) == 0:
            print("Nenhuma leitura cadastrada.")

        else:
            media = sum(leituras) / len(leituras)

            print("\n======= RELATÓRIO =======")
            print(f"Leituras registradas: {leituras}")
            print(f"Quantidade de leituras: {len(leituras)}")
            print(f"Média de iluminação: {media:.2f}")
            print(f"Maior valor: {max(leituras)}")
            print(f"Menor valor: {min(leituras)}")

    # OPÇÃO 3
    elif opcao == "3":

        if len(leituras) == 0:
            print("Nenhuma leitura cadastrada.")

        else:
            contador_escuro = 0

            for leitura in leituras:
                if leitura < 30:
                    contador_escuro += 1

            print("\n======= ANÁLISE =======")
            print(f"Ambientes escuros encontrados: {contador_escuro}")

            if contador_escuro > 0:
                print("Atenção: existem ambientes com baixa iluminação!")

            else:
                print("Todos os ambientes possuem iluminação adequada.")

    # OPÇÃO 4
    elif opcao == "4":
        print("Encerrando sistema...")
        break

    # OPÇÃO INVÁLIDA
    else:
        print("Opção inválida. Tente novamente.")


# JOVI SafeVision

##
# NOME: Gustavo Leal   RM:569361
# NOME: Matheus Mendes RM:569559
# NOME: Matheus Sato   RM:569392

# O sistema simula o monitoramento de iluminação da câmera JOVI,
# registrando valores e gerando relatórios automáticos utilizando listas em Python.

# Funcionalidades

# Registrar níveis de iluminação
# Exibir relatório das leituras
# Identificar ambientes escuros
# Encerrar o sistema

# Conceitos Utilizados

# Variáveis
# Listas
# if, elif e else
# while e for
# append()
# sum()
# len()

# Uso de Listas

# As listas foram usadas para armazenar os níveis de iluminação
# informados pelo usuário.

# Exemplo:

leituras = [80, 60, 100]

# Adicionar novos valores:

leituras.append(valor)

# Regras do Sistema

# Valores permitidos: 0 a 100
# Valores inválidos são rejeitados
# Iluminação abaixo de 30 é considerada baixa

# Conclusão

# O projeto aplicou os principais conceitos de Python de forma prática,
# utilizando listas para organizar e analisar os dados de iluminação da câmera.