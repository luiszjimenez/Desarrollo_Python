# Recursividad : Es una tecnica usada en Programacion para resolver  problemas que implican la repeticion de un proceso
import math

def factorial(n):
    if n == 0: 
        return 1
    else:
        print(math.pi * n)
        return n * factorial(n - 1)



def es_primo(num, n=2):
    if n >= num:
        print("Es primo")
        return True
    elif num % n != 0:
        return es_primo(num, n + 1)
    else:
        print("No es primo", n, "es divisor")
        return False

es_primo(
    int(
        input("Ingrese un numero:")
        )
)