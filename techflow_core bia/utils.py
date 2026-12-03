
# TECHFLOW CORE
# ETAPA 07 - BIBLIOTECA UTILITARIA

import os


def limpar_tela():
    """Limpa o terminal conforme o sistema operacional."""
    os.system("cls" if os.name == "nt" else "clear")


def exibir_cabecalho(titulo):
    """Exibe um cabecalho organizado com o titulo informado."""
    print("\n" + "=" * 45)
    print(titulo.center(45))
    print("=" * 45)


def validar_texto_nao_vazio(mensagem):
    """Solicita um texto e impede que o usuario informe um valor vazio."""
    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("Erro: este campo nao pode ficar vazio.")


def validar_prioridade():
    """Solicita e valida uma prioridade Baixa, Media ou Alta."""
    prioridades = {
        "baixa": "Baixa",
        "media": "Média",
        "média": "Média",
        "alta": "Alta"
    }

    while True:
        prioridade = validar_texto_nao_vazio(
            "Digite a prioridade (Baixa, Media ou Alta): "
        ).casefold()

        if prioridade in prioridades:
            return prioridades[prioridade]

        print("Prioridade invalida. Escolha Baixa, Media ou Alta.")


def formatar_cep(cep):
    """Remove caracteres nao numericos e formata um CEP com oito digitos."""
    numeros = "".join(caractere for caractere in cep if caractere.isdigit())

    if len(numeros) != 8:
        raise ValueError("O CEP deve conter exatamente oito digitos.")

    return f"{numeros[:5]}-{numeros[5:]}"
