# Concepto de variables en Python
# Al declarar una variable se reserva un espacio en memoria del computador para almacenar el dato.
# La declaracion de variables son de typado dinamico.
# Existe 3 formas estandar de crear nombres de variables (camelCase, snake_case, PascalCase)
# Ejemplo camelCase: nombreCompleto,
# Ejemplo snake_case nombre_completo, --> Recomendado por python
# Ejemplo PascalCase: NombreCompleto)

import sys

a = "Marcelo"
print(a)
a = 1
a = 34
b = 124
c =  a + b
print("El resultado de la suma es: ",c)

# Las variables en python se declaran, definen y redefinen
z = 23
z += 45
y = 232
y *= 2
x = z - y
print("El residuo es:",x)

#Concatenacion y esto aplica solo para caracteres y cadenas de caracteres
nombre = 'Lucas'
Saludo = 'Hola ¿Como estas?'

concatenacion = Saludo +" "+ nombre
print(concatenacion)

# Al definir el nombre de una variable hay que tomar en cuenta que python es case sensitive
a = 5
A = 'Jose'
#f = a +" "+ A
#print(f)


nombre = 'Marcelo'
bienvenida = f"Estas python en su version --> {sys.version}"
Saludo = f'Hola {nombre} ¿Como estas?'
 #con el operador del liberamos el espacio de memoria que reservamos cuando declaramos la variable nombre
print(nombre)
del nombre
#print(nombre)
# Al definir el nombre de una variable hay que tomar en cuenta que python es case sensitive
a = 5
boleano = True
float = 3.1416
A = 'Jose'

print(f"{a}, {A}, {boleano}, {float}") 


#Operadores de pertenencia
name = 'marcelo'
getting = f'Hi, {name}, How is your Day?'

print('you' in getting) #True
print('Marcelo' in getting) #False 

nombre_Mayuscula = name.capitalize() # Metodo que coloca la primera letra del string en mayuscula
nombre_mayuscula = name.upper()
print(nombre_mayuscula)

print('you' not in getting) #True
print(f'{nombre_mayuscula}' not in getting, nombre_mayuscula) #False 