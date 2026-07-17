def fator(n):
   if n == 0 or n == 1:
       return 1
   return n * fator(n - 1)
numero = int(input("Digite um número para calcular o fatorial: "))
print(f"O fatorial de {numero} é {fator(numero)}")