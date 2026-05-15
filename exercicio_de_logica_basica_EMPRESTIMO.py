# O programa deve:
# Pedir o nome da pessoa
# Pedir o salário da pessoa
# Pedir o valor do empréstimo
#
# Verificar:
# Se o valor do empréstimo for menor ou igual ao salário:
# Mostrar "Empréstimo aprovado"
#
# Se o valor do empréstimo for até duas vezes o salário:
# Mostrar "Em análise"
#
# Caso contrário:
# Mostrar "Empréstimo negado"
#
# Mostrar também:
# Nome da pessoa
# Salário
# Valor do empréstimo
# Resultado final


nome = input("Digite seu nome completo:")
salario = float(input("Qual seu salario: R$"))
valor_emprestimo = float(input("Qual valor desejado: R$"))

if valor_emprestimo <= salario:

    resultado = "emprestimo aprovado"

elif valor_emprestimo <= 2 * salario:
    
    resultado = "emprestimo esta em analise"
    
else:
    
    resultado = "emprestimo negado"

print("Sr(a)", nome)
print("Seu salario e de R$" , salario)
print("Seu pedido foi de R$" ,valor_emprestimo)
print("Seu" , resultado)






#CODIGO DO CHATGPT

nome = input("Digite seu nome completo: ")
salario = float(input("Qual seu salario: R$ "))
valor_emprestimo = float(input("Qual valor desejado: R$ "))

if valor_emprestimo <= salario:

    resultado = "emprestimo aprovado"

elif valor_emprestimo <= 2 * salario:

    resultado = "emprestimo esta em analise"

else:

    resultado = "emprestimo negado"

print("Sr(a)", nome)
print("Seu salario e de R$", salario)
print("Seu pedido foi de R$", valor_emprestimo)
print("Seu", resultado)
