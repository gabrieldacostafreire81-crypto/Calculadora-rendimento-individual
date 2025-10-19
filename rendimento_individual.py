nome = (input('digite o nome do jogador avaliado: '))

partidas = int(input('numero de partidas jogadas: '))
gols = int(input('numero de gols marcados: '))
assistencias = int(input('numero de assistencias realizadas: '))

# calculos das medias

gols_por_partidas = gols / partidas
assistencias_por_partidas = assistencias / partidas
numero_total_de_contribuicoes = gols + assistencias
contribuicoes_por_partidas = numero_total_de_contribuicoes / partidas

print(f'os numeros de {nome}')
print(f'media de gols por partidas: {gols_por_partidas:.2f}')
print(f'media de assistencias por partidas: {assistencias_por_partidas:.2f}')
print(f'numero totais de contribuiçoes (gols + assistencias): {numero_total_de_contribuicoes}')
print(f'media de contribuicoes (gols + assistencias) por partidas: {contribuicoes_por_partidas:.2f}')
