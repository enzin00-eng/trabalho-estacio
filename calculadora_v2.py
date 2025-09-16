saida = ''

def adicao(num1, num2):
    return num1 + num2

def subtracao(num1, num2):
    return num1 - num2

def multiplicacao(num1, num2):
    return num1 * num2

def divisao(num1, num2):
    if num2 != 0:
        return num1 / num2
    else:
        return "Erro: Divisão por zero não é permitida"
    
def calculadora(num1, num2, operacao):
    if operacao == "adição" or operacao =="+":
        return adicao(num1, num2)
    elif operacao == "subtração" or operacao == "-":
        return subtracao(num1, num2)
    elif operacao == "multiplicação" or operacao == "*":
        return multiplicacao(num1, num2)
    elif operacao == "divisão" or operacao == "/":
        return divisao(num1, num2)
    else:
        return "Operação inválida"

while saida.lower() != 'n':
    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        operacao = input("Digite a operação desejada (adição, subtração, multiplicação, divisão): ").lower()
        resultado = calculadora(num1, num2, operacao)
        print("Resultado da operação:", resultado)
    except ValueError:
        print("Erro: Digite apenas números válidos.")
    saida = input("Deseja continuar? (S/N): ")