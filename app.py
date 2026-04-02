excelente = 0
ruim = 0

for i in range(10):  # usa 10 pra testar
    print(f"\nEntrevistado {i+1}")
    
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    
    print("Opinião:")
    print("1 - EXCELENTE")
    print("2 - BOM")
    print("3 - RUIM")
    
    opiniao = int(input("Escolha (1/2/3): "))
    
    if opiniao == 1:
        excelente += 1
    elif opiniao == 3:
        ruim += 1

print("\nRESULTADO:")
print("EXCELENTE:", excelente)
print("RUIM:", ruim)