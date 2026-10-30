his = []
totalBruto = 0
totalDescontos = 0
totalFinal = 0

sisControl = 1

while sisControl:
    clientAge = int(input("Digite sua Idade: "))
    accValue = float(input("Digite o valor da compra (0 - Sair): "))

    if accValue == 0:
        sisControl = 0
        break
    if clientAge < 0 or accValue < 0:
        print("Valor ou idade inválidos. Tenta novamente,")
        continue
    originalValue = accValue

    # Descontos
    if clientAge >= 65:
        accValue *= 0.8

    if accValue > 100:
        accValue *= 0.9

    desconto = originalValue - accValue

    # Historico 
    his.append({
        "valor_original": originalValue,
        "idade": clientAge,
        "desconto": desconto,
        "valor_final": accValue
    })

    # Atualizo Dados
    totalBruto += originalValue
    totalDescontos += desconto
    totalFinal += accValue

    print(f"Valor final: R$ {accValue:.2f}")

print("\n... TRANSAÇOES DO DIA ...")
print(f"Quant de compras: {len(his)}")
print(f"Total bruto: R$ {totalBruto:.2f}")
print(f"Total de descontos: R$ {totalDescontos:.2f}")
print(f"Total final: R$ {totalFinal:.2f}")


# 9 (