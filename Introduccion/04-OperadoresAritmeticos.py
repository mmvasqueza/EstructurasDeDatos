# Operadores aritmeticos en python 

# operadores_aritmeticos = { 
# 'Suma':'+',
# 'Resta':'-', 
# 'Multiplicion o Producto':'*'
# 'Division': '/',
# 'Modulo':'%',
# 'Exponente':'**',
# 'Division baja':'//')
# }

#Explicacion
#1 -> Suma (+)
numero1 = -767
numero1 = 767
numero2 = 5  + numero1
resultado = numero1 + numero2
print(resultado)

#2 -> Resta(-)
resta = resultado - (numero2 + numero1)
print ('El resultado de la Resta es: ', resta , type(resta))

# --> Multiplicacion (*)
multiplicacion = resultado * resultado - resultado + numero1 - numero2
print ('El resultado de la Multiplicacion es: ', multiplicacion, type(multiplicacion))

#-- Division o Residuo (/) --> cabe destacar que para el resultado siempres sera un numero flotante
division = multiplicacion / numero1
print ('El resultado de la Division es: ', division , type(division))

#Modulo/resto (%): muestra el numero que resta despues de que el numero1 lo incluya dentro de la variable division
resto = numero1 % division
print('El numero restantes es: ', resto, type(resto))

#Exponente (**)
resultado_potencia = division ** 3
print('El numero elevado al cubo es: ', resultado_potencia, type(resultado_potencia))

# Division baja (//) --> Significa que tomara el numero con decimales y lo redonde a un numero entero ejemplo 2.3232 --> 2
division_baja = multiplicacion // numero1
print ('El resultado de la Division es: ', division_baja , type(division_baja))