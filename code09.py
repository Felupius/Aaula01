
print("=== Calculadora de Salário ===")

valor_hora = float(input("Valor pago por hora (ex: 25.00): R$ "))
horas_trabalhadas = float(input("Número de horas trabalhadas no mês (ex: 160): "))

salario_bruto = valor_hora * horas_trabalhadas
desconto_inss = salario_bruto * 0.11
salario_liquido = salario_bruto - desconto_inss

print("\n=== Resultado ===")
print(f"Salário Bruto:   R$ {salario_bruto:.2f}")
print(f"Desconto INSS (11%): R$ {desconto_inss:.2f}")
print(f"Salário Líquido: R$ {salario_liquido:.2f}")

print("\nPrograma concluído!")

