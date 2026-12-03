
# TECHFLOW CORE
# ETAPA 05 - SINTAXE FUNDAMENTAL E CLEAN CODE

PRIORIDADE_ALTA = 4
PRIORIDADE_MEDIA = 2
PRAZO_URGENTE = 1

total_chamados = 0
total_prioridade_alta = 0
nomes_chamados = []


def calcular_prioridade(urgencia):
    """Define a prioridade de acordo com o nível de urgência."""
    if urgencia >= PRIORIDADE_ALTA:
        return "Alta"
    elif urgencia >= PRIORIDADE_MEDIA:
        return "Media"
    else:
        return "Baixa"


def verificar_prazo(prazo_dias):
    """Classifica o prazo do chamado."""
    if prazo_dias <= PRAZO_URGENTE:
        return "Urgente"
    else:
        return "Normal"


while True:
    nome_chamado = input(
        "Digite o nome do chamado ou 'sair' para encerrar: "
    ).strip()

    if nome_chamado.lower() == "sair":
        break

    if not nome_chamado:
        print("O nome do chamado não pode ficar vazio.")
        continue

    try:
        urgencia = int(input("Digite a urgência (1 a 5): "))
        prazo_dias = int(input("Digite o prazo em dias: "))
    except ValueError:
        print("Erro: digite números inteiros para urgência e prazo.")
        continue

    if urgencia < 1 or urgencia > 5:
        print("A urgência deve estar entre 1 e 5.")
        continue

    if prazo_dias < 0:
        print("O prazo não pode ser negativo.")
        continue

    prioridade = calcular_prioridade(urgencia)
    classificacao_prazo = verificar_prazo(prazo_dias)

    print("\n--- DADOS DO CHAMADO ---")
    print(f"Chamado: {nome_chamado}")
    print(f"Prioridade: {prioridade}")
    print(f"Prazo: {classificacao_prazo}")

    total_chamados += 1
    nomes_chamados.append(nome_chamado)

    if prioridade == "Alta":
        total_prioridade_alta += 1

print("\n--- RESUMO DOS CHAMADOS ---")
print(f"Total de chamados: {total_chamados}")
print(f"Chamados de alta prioridade: {total_prioridade_alta}")
print("Chamados registrados:")

for nome in nomes_chamados:
    print(f"- {nome}")

print("\nProcessamento finalizado.")
