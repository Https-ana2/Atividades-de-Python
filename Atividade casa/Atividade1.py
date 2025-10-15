"""Desafio 1- Peça ao usuário a quantidade inicial de produtos em estoque. Use while para permitir 
registrar vendas e reposições até o usuário digitar “sair”. Ao final, exiba o saldo de produtos."""

print(" ")

estoque = int(input("Digite a quantidade inicial de produtos em estoque: "))

while True:
    acao = input("\nDigite a venda, a reposicao ou 'sair' para encerrar: ").lower()

    if acao == "sair":
        break
    elif acao == "venda":

        qtd = int(input("Quantidade vendida: "))

        if qtd > estoque:

            print("Estoque insuficiente.")

        else:

            estoque -= qtd
            print(f"Feito. Estoque atual: {estoque}")

    elif acao == "reposicao":

        qtd = int(input("Quantidade reposta: "))
        estoque += qtd
        print(f"Feito. Estoque atual: {estoque}")


print(f"\nProdutos em estoque: {estoque}")

print("-------------------------------------------------------------------")

"""Desafio 2 – Cálculo de Média de Temperaturas Semanais Peça as temperaturas de 7
dias usando for.Calcule e exiba:
a média da semana
a maior temperatura
a menor temperatura"""


temperaturas = []

for i in range(1, 8):

    temp = float(input(f"Digite a temperatura do dia {i}: "))
    temperaturas.append(temp)

media = sum(temperaturas)/len(temperaturas)
maior = max(temperaturas)
menor = min(temperaturas)

print(f"\nMédia da semana: {media:.1f}°C")
print(f"Maior temperatura: {maior:.1f}°C")
print(f"Menor temperatura: {menor:.1f}°C")

print("-------------------------------------------------------------------")

"""Desafio 3 – Simulador de Caixa Eletrônico
Peça um valor de saque. Use while para calcular quantas cédulas de 100, 50, 20 e 10 reais são necessárias. 
Exiba o detalhamento do saque.(Exemplo: “2 notas de 100, 1 nota de 50, 1 nota de 20…")
"""

valor = int(input("Digite o valor do saque (múltiplo de 10): "))

notas = [100, 50, 20, 10]
detalhamento = {}

for nota in notas:
    qtd = valor // nota
    if qtd > 0:
        detalhamento[nota] = qtd
        valor -= qtd * nota

print("\nDetalhamento do saque:")
for nota, qtd in detalhamento.items():
    print(f"{qtd} nota(s) de R${nota}")
