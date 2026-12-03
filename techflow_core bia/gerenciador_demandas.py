
# ============================================================
# TECHFLOW CORE
# ETAPA 11 - SPRINT 1
# GERENCIADOR DE DEMANDAS - VERSAO ALPHA 1.0
# ============================================================

from utils import (
    limpar_tela,
    exibir_cabecalho,
    validar_texto_nao_vazio,
    validar_prioridade,
    formatar_cep
)

from integracoes_api import (
    consultar_cotacao_dolar,
    consultar_cep
)


# Lista principal de demandas
demandas = []


def converter_para_float(mensagem):
    """Solicita um valor numerico nao negativo."""

    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))

            if valor < 0:
                print("Erro: o valor nao pode ser negativo.")
                continue

            return valor

        except ValueError:
            print("Erro: digite um valor numerico valido.")


def exibir_detalhes_demanda(demanda):
    """Exibe todos os dados de uma demanda."""

    print("-" * 45)

    for campo, valor in demanda.items():

        if campo == "valor_estimado_brl":
            print(f"Valor em reais: R$ {valor:.2f}")

        elif campo == "valor_estimado_usd":
            if valor is not None:
                print(f"Valor em dolar: US$ {valor:.2f}")
            else:
                print("Valor em dolar: Conversao pendente")

        elif campo == "cotacao_utilizada":
            if valor is not None:
                print(f"Cotacao utilizada: R$ {valor:.4f}")
            else:
                print("Cotacao utilizada: Indisponivel")

        else:
            print(f"{campo.capitalize()}: {valor}")


def cadastrar_demanda():
    """Cadastra uma demanda com valor estimado em reais."""

    exibir_cabecalho("CADASTRAR DEMANDA")

    try:
        identificador = int(input("Digite o ID: "))
    except ValueError:
        print("Erro: o ID deve ser um numero inteiro.")
        return

    if identificador <= 0:
        print("Erro: o ID deve ser maior que zero.")
        return

    for demanda in demandas:
        if demanda["id"] == identificador:
            print("Erro: este ID ja esta cadastrado.")
            return

    titulo = validar_texto_nao_vazio("Digite o titulo: ")
    solicitante = validar_texto_nao_vazio("Digite o solicitante: ")
    prioridade = validar_prioridade()

    while True:
        cep_digitado = validar_texto_nao_vazio("Digite o CEP: ")

        try:
            cep = formatar_cep(cep_digitado)
            break
        except ValueError as erro:
            print(f"Erro: {erro}")

    cidade = validar_texto_nao_vazio("Digite a cidade: ")
    status = validar_texto_nao_vazio("Digite o status: ")

    valor_estimado_brl = converter_para_float(
        "Digite o valor estimado em reais (R$): "
    )

    # Consulta a cotacao do dolar
    resultado = consultar_cotacao_dolar()

    valor_estimado_usd = None
    cotacao_utilizada = None

    if resultado["sucesso"]:
        cotacao_utilizada = resultado["dados"]["valor"]

        if cotacao_utilizada > 0:
            valor_estimado_usd = (
                valor_estimado_brl / cotacao_utilizada
            )

            print("\nConversao realizada com sucesso!")
            print(f"Cotacao utilizada: R$ {cotacao_utilizada:.4f}")
            print(f"Valor em dolar: US$ {valor_estimado_usd:.2f}")
        else:
            print("\nCotacao invalida. Conversao pendente.")

    else:
        print("\nAviso:", resultado["mensagem"])
        print("O valor em reais sera salvo.")
        print("A conversao podera ser realizada posteriormente.")

    nova_demanda = {
        "id": identificador,
        "titulo": titulo,
        "solicitante": solicitante,
        "prioridade": prioridade,
        "cep": cep,
        "cidade": cidade,
        "status": status,
        "valor_estimado_brl": valor_estimado_brl,
        "valor_estimado_usd": valor_estimado_usd,
        "cotacao_utilizada": cotacao_utilizada
    }

    demandas.append(nova_demanda)

    print("\nDemanda cadastrada com sucesso!")


def listar_demandas():
    """Apresenta todas as demandas cadastradas."""

    exibir_cabecalho("LISTA DE DEMANDAS")

    if not demandas:
        print("Nenhuma demanda cadastrada.")
        return

    for demanda in demandas:
        exibir_detalhes_demanda(demanda)


def buscar_demanda():
    """Localiza uma demanda utilizando seu identificador."""

    exibir_cabecalho("BUSCAR DEMANDA")

    try:
        identificador = int(input("Digite o ID da demanda: "))
    except ValueError:
        print("Erro: digite um ID numerico.")
        return

    for demanda in demandas:
        if demanda["id"] == identificador:
            print("\nDemanda encontrada:")
            exibir_detalhes_demanda(demanda)
            return

    print("Demanda nao encontrada.")



def atualizar_status():
    """Atualiza o status de uma demanda cadastrada."""

    exibir_cabecalho("ATUALIZAR STATUS")

    try:
        identificador = int(input("Digite o ID da demanda: "))
    except ValueError:
        print("Erro: digite um ID numerico.")
        return

    demanda_encontrada = None

    for demanda in demandas:
        if demanda["id"] == identificador:
            demanda_encontrada = demanda
            break

    if demanda_encontrada is None:
        print("Demanda nao encontrada.")
        return

    status_validos = [
        "Pendente",
        "Em andamento",
        "Concluída"
    ]

    print("\nStatus disponiveis:")

    for indice, status in enumerate(status_validos, start=1):
        print(f"{indice} - {status}")

    while True:
        novo_status = input("\nDigite o novo status: ").strip()

        status_encontrado = next(
            (
                status for status in status_validos
                if status.casefold() == novo_status.casefold()
            ),
            None
        )

        if status_encontrado:
            demanda_encontrada["status"] = status_encontrado
            print("Status atualizado com sucesso!")
            return

        print("Erro: status invalido. Tente novamente.")

    
def excluir_demanda():
    """Remove uma demanda pelo seu identificador."""

    exibir_cabecalho("EXCLUIR DEMANDA")

    try:
        identificador = int(input("Digite o ID da demanda: "))
    except ValueError:
        print("Erro: digite um ID numerico.")
        return

    for demanda in demandas:
        if demanda["id"] == identificador:
            demandas.remove(demanda)
            print("Demanda excluida com sucesso!")
            return

    print("Demanda nao encontrada.")


def filtrar_por_prioridade():
    """Exibe somente demandas da prioridade selecionada."""

    exibir_cabecalho("FILTRO POR PRIORIDADE")

    if not demandas:
        print("Nenhuma demanda cadastrada.")
        return

    prioridade_escolhida = validar_prioridade()

    encontradas = [
        demanda for demanda in demandas
        if demanda["prioridade"] == prioridade_escolhida
    ]

    if not encontradas:
        print(
            f"Nenhuma demanda com prioridade "
            f"{prioridade_escolhida}."
        )
        return

    print(
        f"\nDEMANDAS COM PRIORIDADE "
        f"{prioridade_escolhida.upper()}"
    )

    for demanda in encontradas:
        exibir_detalhes_demanda(demanda)


def consultar_valor_em_dolar():
    """Atualiza a conversao de uma demanda usando a cotacao atual."""

    exibir_cabecalho("CONVERSAO DE VALOR PARA DOLAR")

    if not demandas:
        print("Nenhuma demanda cadastrada.")
        return

    try:
        identificador = int(input("Digite o ID da demanda: "))
    except ValueError:
        print("Erro: digite um ID numerico.")
        return

    demanda_encontrada = None

    for demanda in demandas:
        if demanda["id"] == identificador:
            demanda_encontrada = demanda
            break

    if demanda_encontrada is None:
        print("Demanda nao encontrada.")
        return

    resultado = consultar_cotacao_dolar()

    if not resultado["sucesso"]:
        print("Erro na conversao:", resultado["mensagem"])
        return

    cotacao = resultado["dados"]["valor"]

    if cotacao <= 0:
        print("Erro: cotacao invalida.")
        return

    valor_brl = demanda_encontrada["valor_estimado_brl"]
    valor_usd = valor_brl / cotacao

    demanda_encontrada["valor_estimado_usd"] = valor_usd
    demanda_encontrada["cotacao_utilizada"] = cotacao

    print("\nConversao atualizada com sucesso!")
    print(f"Valor em reais: R$ {valor_brl:.2f}")
    print(f"Cotacao do dolar: R$ {cotacao:.4f}")
    print(f"Valor em dolar: US$ {valor_usd:.2f}")


def executar_consulta_cep():
    """Consulta um CEP utilizando a integracao ViaCEP."""

    exibir_cabecalho("CONSULTA DE CEP")

    cep_digitado = validar_texto_nao_vazio("Digite o CEP: ")

    try:
        cep = formatar_cep(cep_digitado)
    except ValueError as erro:
        print(f"Erro: {erro}")
        return

    resultado = consultar_cep(cep)

    if resultado["sucesso"]:
        dados = resultado["dados"]

        print("\nENDERECO ENCONTRADO")
        print(f"CEP: {dados.get('cep')}")
        print(f"Logradouro: {dados.get('logradouro')}")
        print(f"Bairro: {dados.get('bairro')}")
        print(f"Cidade: {dados.get('localidade')}")
        print(f"Estado: {dados.get('uf')}")

    else:
        print("Erro:", resultado["mensagem"])


def executar_consulta_cotacao():
    """Consulta e apresenta a cotacao atual do dolar."""

    exibir_cabecalho("COTACAO DO DOLAR")

    resultado = consultar_cotacao_dolar()

    if resultado["sucesso"]:
        dados = resultado["dados"]

        print(f"Moeda: {dados['moeda']}")
        print(f"Valor: R$ {dados['valor']:.4f}")
        print(f"Maxima: {dados['maxima']}")
        print(f"Minima: {dados['minima']}")
        print(f"Data: {dados['data_hora']}")

    else:
        print("Erro:", resultado["mensagem"])


def menu():
    """Apresenta o menu principal da Versao Alpha."""

    while True:
        limpar_tela()
        exibir_cabecalho("TECHFLOW CORE - VERSAO ALPHA 1.0")

        print("1 - Cadastrar demanda")
        print("2 - Listar todas as demandas")
        print("3 - Buscar demanda por ID")
        print("4 - Atualizar status")
        print("5 - Excluir demanda")
        print("6 - Filtrar demandas por prioridade")
        print("7 - Consultar valor estimado em dolar")
        print("8 - Consultar CEP")
        print("9 - Consultar cotacao do dolar")
        print("0 - Sair")

        opcao = input("\nEscolha uma opcao: ").strip()

        if opcao == "1":
            cadastrar_demanda()

        elif opcao == "2":
            listar_demandas()

        elif opcao == "3":
            buscar_demanda()

        elif opcao == "4":
            atualizar_status()

        elif opcao == "5":
            excluir_demanda()

        elif opcao == "6":
            filtrar_por_prioridade()

        elif opcao == "7":
            consultar_valor_em_dolar()

        elif opcao == "8":
            executar_consulta_cep()

        elif opcao == "9":
            executar_consulta_cotacao()

        elif opcao == "0":
            print("Sistema encerrado.")
            break

        else:
            print("Opcao invalida. Tente novamente.")

        input("\nPressione Enter para continuar...")


if __name__ == "__main__":
    menu()
