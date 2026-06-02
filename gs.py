# =====================================================
# AstraLink
# Sistema de Monitoramento de Conectividade Rural
# Projeto desenvolvido para a Global Solution FIAP 2026
#
# Objetivo:
# Monitorar a qualidade da conectividade via satélite
# em comunidades rurais, gerando indicadores,
# alertas e relatórios para auxiliar gestores.
# =====================================================

comunidades = [] # Lista responsável por armazenar todas as comunidades cadastradas


# Permite que o usuário retorne ao menu principal
# após visualizar uma funcionalidade do sistema
def voltar_menu():
    input("Digite 0 para voltar ao menu principal: ")   

# Realiza a validação de entradas numéricas
# garantindo que o usuário informe valores
# dentro do intervalo permitido
def ler_numero(mensagem, minimo, maximo):
    while True:
        try:
            valor = int(input(mensagem))
            if minimo <= valor <= maximo:
                return valor
            print(f"Digite um número entre {minimo} e {maximo}.")
        except ValueError:
            print("Entrada inválida. Digite apenas números.")

# Exibe uma breve apresentação do projeto AstraLink
def mostrar_descricao():
    print("\n===== SOBRE A ASTRALINK =====")
    print("A AstraLink monitora a conectividade via satélite em áreas rurais.")
    print("O sistema acompanha sinal, disponibilidade e consumo de dados.")
    print("Ele ajuda gestores a identificar falhas e priorizar localidades críticas.")
    print("A solução apoia educação, saúde, agricultura e inclusão digital.")
    voltar_menu()

# Permite selecionar o principal tipo de uso da conectividade da comunidade cadastrada
def escolher_tipo_uso():
    print("\nTipo principal de uso:")
    print("1 - Escola Rural")
    print("2 - Posto de Saúde")
    print("3 - Agricultura")
    print("4 - Comunidade Geral")

    opcao = ler_numero("Escolha uma opção: ", 1, 4)

    match opcao:
        case 1:
            return "Escola Rural"
        case 2:
            return "Posto de Saúde"
        case 3:
            return "Agricultura"
        case 4:
            return "Comunidade Geral"

# Realiza o cadastro de uma nova comunidade rural
# armazenando seus dados em uma lista de dicionários
def cadastrar_comunidade():
    print("\n===== CADASTRAR COMUNIDADE =====")

    nome = input("Nome da comunidade: ").strip()

    if nome == "":
        print("Nome inválido. Cadastro cancelado.")
        voltar_menu()
        return

    moradores = ler_numero("Quantidade de moradores: ", 1, 100000)
    tipo_uso = escolher_tipo_uso()

    # Criação do registro da comunidade
    comunidade = {
        "nome": nome,
        "moradores": moradores,
        "tipo_uso": tipo_uso,
        "sinal": 0,
        "disponibilidade": 0,
        "consumo": 0,
        "icr": 0,
        "status": "Sem dados"
    }

    comunidades.append(comunidade)

    print(f"\nComunidade '{nome}' cadastrada com sucesso!")
    voltar_menu()

# Exibe todas as comunidades cadastradas no sistema
# juntamente com suas informações principais
def listar_comunidades():
    print("\n===== COMUNIDADES CADASTRADAS =====")

    if len(comunidades) == 0:
        print("Nenhuma comunidade cadastrada.")
        voltar_menu()
        return

    for i, comunidade in enumerate(comunidades):
        print(f"{i + 1} - {comunidade['nome']} | "
              f"Uso: {comunidade['tipo_uso']} | "
              f"Moradores: {comunidade['moradores']} | "
              f"ICR: {comunidade['icr']} | "
              f"Status: {comunidade['status']}")

    voltar_menu()

# Permite selecionar uma comunidade já cadastrada
# para utilização em outras funcionalidades
def selecionar_comunidade():
    if len(comunidades) == 0:
        print("Nenhuma comunidade cadastrada.")
        return None

    print("Escolha uma comunidade:")

    for i, comunidade in enumerate(comunidades):
        print(f"{i + 1} - {comunidade['nome']}")

    escolha = ler_numero("Digite o número da comunidade: ", 1, len(comunidades))
    return comunidades[escolha - 1]

# Registra os dados de conectividade da comunidade,
# como qualidade do sinal, disponibilidade e consumo
def registrar_conectividade():
    print("\n===== REGISTRAR CONECTIVIDADE =====")

    comunidade = selecionar_comunidade()

    if comunidade is None:
        voltar_menu()
        return

    print("\nDigite valores de 0 a 100.")

    comunidade["sinal"] = ler_numero("Qualidade do sinal via satélite: ", 0, 100)
    comunidade["disponibilidade"] = ler_numero("Disponibilidade da conexão: ", 0, 100)
    comunidade["consumo"] = ler_numero("Consumo de dados: ", 0, 100)

    print("\nDados registrados com sucesso!")
    voltar_menu()

# Classifica o Índice de Conectividade Rural (ICR)
# em Excelente, Boa, Atenção ou Crítica
def classificar_icr(icr):
    if icr >= 90:
        return "Excelente"
    elif icr >= 70:
        return "Boa"
    elif icr >= 50:
        return "Atenção"
    else:
        return "Crítica"

# Calcula o ICR utilizando a fórmula:
# ICR = (0.6 * sinal) + (0.4 * disponibilidade)
# Quanto maior o resultado, melhor a conectividade.
def calcular_icr_individual(comunidade):
    icr = (0.6 * comunidade["sinal"]) + (0.4 * comunidade["disponibilidade"])
    comunidade["icr"] = round(icr, 2)
    comunidade["status"] = classificar_icr(comunidade["icr"])

# Permite calcular e exibir o ICR de uma comunidade específica
def calcular_icr():
    print("\n===== CALCULAR ICR =====")

    comunidade = selecionar_comunidade()

    if comunidade is None:
        voltar_menu()
        return

    calcular_icr_individual(comunidade)

    print(f"\nComunidade: {comunidade['nome']}")
    print(f"Sinal: {comunidade['sinal']}")
    print(f"Disponibilidade: {comunidade['disponibilidade']}")
    print(f"ICR: {comunidade['icr']}")
    print(f"Status: {comunidade['status']}")

    voltar_menu()

# Atualiza automaticamente o ICR de todas as comunidades cadastradas no sistema
def atualizar_icrs():
    for comunidade in comunidades:
        calcular_icr_individual(comunidade)

# Exibe apenas as comunidades classificadas como críticas (ICR menor que 50)
def listar_criticas():
    print("\n===== COMUNIDADES CRÍTICAS =====")

    if len(comunidades) == 0:
        print("Nenhuma comunidade cadastrada.")
        voltar_menu()
        return

    atualizar_icrs()

    encontrou = False

    for comunidade in comunidades:
        if comunidade["icr"] < 50:
            encontrou = True
            print(f"- {comunidade['nome']} | "
                  f"ICR: {comunidade['icr']} | "
                  f"Uso: {comunidade['tipo_uso']} | "
                  f"Moradores impactados: {comunidade['moradores']}")

    if not encontrou:
        print("Nenhuma comunidade em estado crítico.")

    voltar_menu()

# Gera um relatório geral contendo:
# quantidade de comunidades
# média geral do ICR
# melhor conexão
# pior conexão
# número de comunidades críticas
def gerar_relatorio():
    print("\n===== RELATÓRIO GERAL =====")

    if len(comunidades) == 0:
        print("Nenhuma comunidade cadastrada.")
        voltar_menu()
        return

    atualizar_icrs()

    soma = 0
    criticas = 0
    melhor = comunidades[0]
    pior = comunidades[0]

    for comunidade in comunidades:
        soma += comunidade["icr"]

        if comunidade["icr"] < 50:
            criticas += 1

        if comunidade["icr"] > melhor["icr"]:
            melhor = comunidade

        if comunidade["icr"] < pior["icr"]:
            pior = comunidade

    media = soma / len(comunidades)

    print(f"Total de comunidades cadastradas: {len(comunidades)}")
    print(f"Média geral do ICR: {media:.2f}")
    print(f"Melhor conexão: {melhor['nome']} | ICR: {melhor['icr']}")
    print(f"Pior conexão: {pior['nome']} | ICR: {pior['icr']}")
    print(f"Comunidades críticas: {criticas}")

    voltar_menu()

# Simula uma falha de conectividade em uma comunidade,
# reduzindo artificialmente os valores de sinal
# e disponibilidade para testar o sistema
def simular_falha():
    print("\n===== SIMULAR FALHA DE CONEXÃO =====")

    comunidade = selecionar_comunidade()

    if comunidade is None:
        voltar_menu()
        return

    comunidade["sinal"] = 20
    comunidade["disponibilidade"] = 15
    comunidade["consumo"] = 95

    calcular_icr_individual(comunidade)

    print(f"\nFalha simulada na comunidade: {comunidade['nome']}")
    print(f"Sinal: {comunidade['sinal']}")
    print(f"Disponibilidade: {comunidade['disponibilidade']}")
    print(f"Consumo: {comunidade['consumo']}")
    print(f"ICR: {comunidade['icr']}")
    print(f"Status: {comunidade['status']}")

    voltar_menu()

# Exibe todas as opções disponíveis para o usuário
def exibir_menu():
    print("\n===== AstraLink =====")
    print("1 - Sobre o projeto")
    print("2 - Cadastrar comunidade")
    print("3 - Registrar conectividade")
    print("4 - Calcular ICR")
    print("5 - Listar comunidades críticas")
    print("6 - Gerar relatório geral")
    print("7 - Listar todas as comunidades")
    print("8 - Simular falha de conexão")
    print("9 - Sair")

# Função principal do sistema
def main():
    while True:
        exibir_menu()
        opcao = ler_numero("Escolha uma opção: ", 1, 9)
        # Direciona o usuário para a funcionalidade escolhida
        match opcao:
            case 1:
                mostrar_descricao()
            case 2:
                cadastrar_comunidade()
            case 3:
                registrar_conectividade()
            case 4:
                calcular_icr()
            case 5:
                listar_criticas()
            case 6:
                gerar_relatorio()
            case 7:
                listar_comunidades()
            case 8:
                simular_falha()
            case 9:
                print("\nEncerrando o AstraLink. Até mais!")
                break

main()