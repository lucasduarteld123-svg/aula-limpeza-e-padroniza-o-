preco_bruto = ["R$ 15,90", "R$ 49,99", "R$ 5,50", " R$ 120,00 "]
pecos_numericos = []
for preco in preco_bruto:
    preco_limpo = preco.strip().replace("R$ ", "").replace(",", ".")
    preco_float = float(preco_limpo)
    pecos_numericos.append(preco_float)
print(pecos_numericos)