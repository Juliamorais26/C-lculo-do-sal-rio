print("Cálculo do seu salário")

nome = input("Digite o seu nome:")
horas = float(input("Digite as horas trabalhada:"))
dependente = float(input("Digite o número de dependentes:"))

rhoras = horas * 12
rdependente = dependente * 40
bruto = rhoras + rdependente

inss = bruto * 0.085
ir = bruto * 0.05
liquido = bruto - inss - ir

print(f"Nome: {nome}")
print(f"O salário bruto é: {bruto:.2f}")
print(f"O desconto do INSS: {inss:.2f}")
print(f"O desconto do IR: {ir:.2f}")
print(f"O salário líquido é: {liquido:.2f}")


