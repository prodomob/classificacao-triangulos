#ESTRUTURAS CONDICIONAIS EM PYTHON: CLASSIFICAÇÃO DE TRIÂNGULOS

print('=' * 35)
print('   CLASSIFICAÇÃO DE TRIÂNGULOS')
print('=' * 35)

a = float(input('Medida do primeiro lado: '))
b = float(input('Medida do segundo lado: '))
c = float(input('Medida do terceiro lado: '))

#Opcional
print('\nAnalisando os valores informados...')

# Validação dos lados
if a <= 0 or b <= 0 or c <= 0:
    print('Todos os lados devem ser maiores que zero.')

#Verificação da condição de existência
elif a + b <= c or a + c <= b or b + c <= a:
    print('As medidas informadas não formam um triângulo.')

# Classificação
elif a == b == c:
    print('\nTriângulo EQUILÁTERO')

elif a == b or a == c or b == c:
    print('\nTriângulo ISÓSCELES')

else:
    print('\nTriângulo ESCALENO.')
    print('\nTriângulo ESCALENO.')

