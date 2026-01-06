

import re


def validar_cpf(cpf: str) -> bool:
    """
    Esta função recebe uma STRING (cpf)
    e verifica se ela segue o padrão brasileiro:
    000.000.000-00
    """
    padrao = r"^\d{3}\.\d{3}\.\d{3}-\d{2}$"
    return bool(re.match(padrao, cpf))


def calcular_total(idade: int, anos_trabalho: int) -> int:

    return idade + anos_trabalho


def main():
    print("=== CADASTRO SIMPLES EM PYTHON ===\n")

    cpfs_invalidos = []

    while True:
        cpf = input("Digite seu CPF (000.000.000-00): ")

        if validar_cpf(cpf):
            break
        else:
            print("CPF inválido. Tente novamente.\n")
            cpfs_invalidos.append(cpf)

    nome = input("Digite seu nome completo: ")

    try:
        idade = int(input("Digite sua idade: "))
        anos_trabalhados = int(input("Digite seus anos de trabalho: "))
    except ValueError:
        print("\nErro: você deve digitar apenas números inteiros.")
        return

    total = calcular_total(idade, anos_trabalhados)

    dados_fixos = (cpf, nome)

    cadastro = {
        "cpf": cpf,
        "nome": nome,
        "idade": idade,
        "anos_trabalhados": anos_trabalhados,
        "total_idade_trabalho": total
    }

    print("\n=== RESULTADO ===")
    print(f"Nome: {cadastro['nome']}")
    print(f"CPF: {cadastro['cpf']}")
    print(f"Idade: {cadastro['idade']}")
    print(f"Anos Trabalhados: {cadastro['anos_trabalhados']}")
    print(f"Soma Idade + Trabalho: {cadastro['total_idade_trabalho']}")

    if cpfs_invalidos:
        print("\nTentativas de CPF inválidas:")
        for cpf_errado in cpfs_invalidos:
            print("-", cpf_errado)


if __name__ == "__main__":
    main()

"""Finalizado em 06/01/2026 por Wesley Domiciano"""