#1
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# Programa principal
num = int(input("Ingrese un número: "))

for i in range(1, num + 1):
    print(f"Factorial de {i} = {factorial(i)}")

#2
def fibonacci(pos):
    if pos == 0:
        return 0
    elif pos == 1:
        return 1
    else:
        return fibonacci(pos - 1) + fibonacci(pos - 2)


num = int(input("Ingrese cuántos términos de Fibonacci desea ver: "))

print("Serie de Fibonacci:")
for i in range(num):
    print(fibonacci(i))

#3
def potencia(base, exp):
    if exp == 0:
        return 1
    else:
        return base * potencia(base, exp - 1)


# Programa principal
b = int(input("Base: "))
e = int(input("Exponente: "))

print(f"{b}^{e} = {potencia(b, e)}")

#4
def decimal_a_binario(n):
    if n == 0:
        return ""
    else:
        return decimal_a_binario(n // 2) + str(n % 2)


num = int(input("Ingrese un número decimal: "))

binario = decimal_a_binario(num)
print(f"El número binario es: {binario if binario != '' else '0'}")

#5
def es_palindromo(palabra):
    if len(palabra) <= 1:
        return True
    if palabra[0] != palabra[-1]:
        return False
    return es_palindromo(palabra[1:-1])


texto = input("Ingrese una palabra: ")
print(es_palindromo(texto))

#6
def suma_digitos(n):
    if n < 10:
        return n
    else:
        return (n % 10) + suma_digitos(n // 10)


num = int(input("Ingrese un número: "))
print("Suma de dígitos:", suma_digitos(num))

#7
def contar_bloques(n):
    if n == 1:
        return 1
    else:
        return n + contar_bloques(n - 1)


num = int(input("Ingrese niveles de la pirámide: "))
print("Bloques totales:", contar_bloques(num))

#8
def contar_digito(numero, digito):
    if numero == 0:
        return 0
    ultimo = numero % 10
    return (1 if ultimo == digito else 0) + contar_digito(numero // 10, digito)


num = int(input("Ingrese el número: "))
d = int(input("Ingrese el dígito a buscar: "))

print("Aparece:", contar_digito(num, d), "veces")

