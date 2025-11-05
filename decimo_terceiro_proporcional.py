from datetime import datetime

def calcular_decimo_terceiro(salario, data_inicio, data_fim=None):
    """
    Calcula o décimo terceiro proporcional com base na data de início e fim.
    """
    if data_fim is None:
        data_fim = datetime.today()
    
    # converter data_inicio para datetime
    inicio = datetime.strptime(data_inicio, "%d/%m/%Y")
    
    if inicio > data_fim:
        raise ValueError("A data de início não pode ser depois da data de cálculo.")

    # calcular meses trabalhados no ano da data_fim
    meses_trabalhados = 0
    for mes in range(1, data_fim.month + 1):
        if mes < inicio.month and inicio.year == data_fim.year:
            continue
        if inicio.year == data_fim.year and mes == inicio.month and inicio.day > 15:
            continue
        meses_trabalhados += 1

    # décimo terceiro proporcional
    decimo_terceiro = (salario / 12) * meses_trabalhados
    return meses_trabalhados, decimo_terceiro

def main():
    print("=== Cálculo do 13º salário proporcional ===")

    while True:
        salario_input = input("Digite seu salário mensal (R$): ").replace(',', '.').strip()
        try:
            salario = float(salario_input)
            if salario <= 0:
                raise ValueError
            break
        except ValueError:
            print("Valor inválido. Por favor, digite um salário válido (número positivo).")

    while True:
        data_inicio = input("Digite a data de início do trabalho (DD/MM/AAAA): ").strip()
        try:
            # só testa a conversão, sem calcular ainda
            datetime.strptime(data_inicio, "%d/%m/%Y")
            break
        except ValueError:
            print("Data inválida. Por favor, digite no formato DD/MM/AAAA.")

    try:
        meses, valor = calcular_decimo_terceiro(salario, data_inicio)
        print(f"\nMeses trabalhados no ano atual: {meses}")
        print(f"Décimo terceiro proporcional: R$ {valor:.2f}")
    except Exception as e:
        print("Erro:", e)

if __name__ == "__main__":
    main()
