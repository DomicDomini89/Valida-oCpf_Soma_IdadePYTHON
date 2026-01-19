import re
def validar_cep( cep: str) -> bool:
    """
    Valida se o CEP fornecido está no formato correto (XXXXX-XXX ou XXXXXXXX).
    
    Args:
        cep (str): O CEP a ser validado.
        
    Returns:
        bool: True se o CEP for válido, False caso contrário.
    """
    padrao = r'^\d{5}-?\d{3}$'
    return bool(re.match(padrao, cep))



def calcular_frete (cep: str, peso: int) -> int:
    """
    Calcula o valor do frete com base no CEP e no peso do pacote.
    
    Args:
        cep (str): O CEP de destino.
        peso (float): O peso do pacote em kg.
        
    Returns:
        float: O valor do frete.
    """
    if not validar_cep(cep):
        raise ValueError("CEP inválido.")
    
    # Exemplo simples de cálculo de frete
    valor_base = 10  # Valor base do frete
    valor_por_kg = 2  # Valor adicional por kg
    
    frete = valor_base + (valor_por_kg * peso)
    return frete


def main():
    cep = input("Digite o CEP de destino (formato XXXXX-XXX ou XXXXXXXX): ")
    peso = int (input("Digite o peso do pacote em kg: "))
    
    try:
        valor_frete = calcular_frete(cep, peso)
        print(f"O valor do frete para o CEP {cep} com peso {peso} kg é: R$ {valor_frete:.2f}")
    except ValueError as e:
        print(e)