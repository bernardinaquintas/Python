# Primeiro o meu programa faz a leitura do primeiro e do segundo número (Entrada de dados)
n1 = int(input("Digite o primeiro número:"));
n2 = int(input("Digite o segundo número:"));

# Depois ele vai fazer a compração usando o if, elif e o else (Processamento de dados).
if n1 > n2:
    print("O maior número é:", n1);
elif n2 > n1:
    print("O maior número é:", n2);
else: 
    print("Os números são iguais");