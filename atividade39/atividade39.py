# Sistema de Pedidos Online
# Peça o valor total do pedido e o método de entrega: "retirada" ou "entrega".

# Se for entrega e o valor for menor que R$ 50, cobre taxa de R$ 10.

# Caso contrário, o frete é grátis.
# Mostre o valor final a pagar.
valor = float(input("Digite o valor da compra:"))
metodo = str(input("Digite o método de entrega (retirada ou entrega): "))
if metodo == "entrega" and valor < 50:
    print(f"O valor a pagar será: {valor+10}")
else:
    print(f"O valor a pagar será: {valor}")    