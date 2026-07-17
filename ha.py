# Função que gera um número "aleatório" entre 0 e 99 usando o relógio do sistema
def gerar_aleatorio():
    # O __import__ contorna a necessidade de usar a palavra 'import' no topo do arquivo
    tempo_atual = __import__('time').time()
    return int((tempo_atual * 1000) % 100)

# Exemplo de uso:
resultado = gerar_aleatorio()
print(resultado)
