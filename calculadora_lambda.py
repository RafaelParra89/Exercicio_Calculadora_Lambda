'''Joana está participando de um processo seletivo para uma vaga de desenvolvedora e recebeu um desafio técnico de criar uma calculadora para somar, subtrair,
multiplicar e dividir dois números.

Sua tarefa é criar um programa usando funções lambda que receba dois números e um operador matemático escolhido pelo usuário (+, -, * ou /) e exiba o resultado correspondente.

Exemplo de entrada:


Digite o primeiro número: 10   
Digite o segundo número: 5   
Escolha a operação (| + | - | * | / |): + 
'''

soma = lambda x, y: x + y
subtrai = lambda x, y: x - y
multiplica = lambda x, y: x * y
divide = lambda x, y: x / y if y != 0 else "Erro! Divisão por 0"

x = float(input("Digite o primeiro número: "))
y = float(input("Digite o segundo número: "))

operacao = input("Escolha a operação (|+|, |-|, |*|, |/|): ")

if operacao == "+":
    print(f"O resultado da soma de {x} e {y} é: {soma(x, y)}")
elif operacao == "-":
    print(f"O resultado da subtração de {x} e {y} é: {subtrai(x, y)}")
elif operacao == "*":
    print(f"O resultado da multiplicação de {x} e {y} é: {multiplica(x, y)}")
elif operacao == "/":
    print(f"O resultado da divisão de {x} e {y} é: {divide(x, y)}")
else:
    print("Operação inválida")