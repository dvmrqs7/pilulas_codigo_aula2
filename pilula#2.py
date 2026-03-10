import random
#leitura
cotação = float(input('Digite a cotação atual do dólar:'))
#processamento
variacao = random.uniform(-0.015 , 0.015)
nova_cotacao = cotação * (1 + variacao)
#saída
print(f'Variação simulada: {variacao:.3%}')
print(f'Nova cotação: {nova_cotacao:.2f}')
