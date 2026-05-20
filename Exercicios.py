# EX1
# O usuário digitou "25" como sua idade em um formulário.
# Converta para inteiro e calcule a idade que ele terá
# daqui a 5 anos.

idade = 25
idade_atual = int(idade)
idade_futura = idade_atual + 5
print(f"Idade atual: {idade_atual} anos")
print(f"Daqui a 5 anos. O usuário terá: {idade_futura}")

# EX2
# Converta o número de ponto flutuante 7.999
# para inteiro e observe o resultado.

flutuante = float(7.999)
flutuante_inteiro = int(flutuante)
print('\n'f"O valor inteiro do numero {flutuante} é: {flutuante_inteiro}")

# EX3
# Converta a string "-3.14" para float
# e multiplique o resultado por 2.

valor = float(-3.14)
resultado = valor * 2
print('\n'f"O valor é: {valor} e ele multiplicado por 2 é: {resultado}")

# EX4
# Tente converter a string "cento e vinte"
# para inteiro e observe o que acontece.

"""
texto = "cento e vinte"
numero = int(texto)
print('\n'f"numero = {numero}")

"""
# EX5
# Converta o número 42 para string
# e concatene com a palavra " respostas".

numero = 42
texto = str(numero)
resultado = texto + " respostas"
print('\n', resultado)


# EX6
# Use a função complex() para criar
# um número complexo com parte real 3
# e parte imaginária 5.

complexo = complex(3, 5)
print('\n', complexo)

# EX7
# Converta o número 0 para booleano
# e mostre o resultado.

numero2 = 0
resultado2 = bool(numero2)
print('\n'f"o numero {numero2} em forma de booleano, é {resultado2}")


# EX8
# Converta o número -100 para booleano
# e mostre o resultado.

n = -100
b = bool(n)
print('\n'f"O valor de {n} em booleano é: {b}")

# EX9
# Converta o número 3.1415 para inteiro
# e depois para string, tudo em uma única linha.

n1 = 3.1415
tipos = str(int(3.1415))
print('\n'f"Tipo: {type(tipos)}" )
      
# EX10
# Some um número inteiro (5) com um float (2.3)
# e verifique qual é o tipo do resultado.

v1 = int(5)
v2 = float(2.3)
resultado3 = v1 + v2
print('\n'f"O resultado é {resultado3} e o tipo é {type(resultado3)}")