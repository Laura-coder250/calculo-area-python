# Paso 1: Solicitar entrada el usuario
radio = float(input("Por favor, ingrese el radio del círculo cuya área quiere calcular: "))

# Paso 2: Calcular el área del círculo utilizando la fórmula area = π * radio^2

import math  #Módulo propio de Python que provee funciones matemáticas
area = math.pi * (radio**2) #math.pi es una variable de tipo flotante


# Paso 3: Mostrar al usuario el resultado
print("El área del círculo con radio", radio, "es", area, ".")