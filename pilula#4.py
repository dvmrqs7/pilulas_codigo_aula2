import statistics as st
#leitura
lote1 = float(input('Produção do Lote 1:'))
lote2 = float(input('Produção do Lote 2:'))
lote3 = float(input('Produção do Lote 3:'))
#processamento
media = st.mean((lote1, lote2, lote3))
desvio = st.stdev((lote1,lote2,lote3))
#saída
print(f'Media: {media:.2f}')
print(f'Desvio Padrão: {desvio:.2f}')

