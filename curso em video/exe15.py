#Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.
quantidade_de_KM = float(input("Informe a quantidade de Quilometros Percorridos  "))
quantidade_de_dias = float(input("Informe a quantidade de dias que o carro foi alugado  "))
preco_do_km = quantidade_de_KM * 0.15
preco_dia = quantidade_de_dias * 60
preco_total = preco_do_km + preco_dia
print(f"O valor total pelo aluguel do veiculo é de {preco_total}")
