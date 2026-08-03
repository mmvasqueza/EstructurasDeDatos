# Los tipo de datos compuestos estan conformados por uno o varios tipos de datos simple

# 1 - Colecciones/Arrays -- Matriz simple 
# Creando una lista puedo modificar los elementos de la lista
lista = ["Marcelo", 'Vasquez', 19, 10101999, True, 1.85]
# elementos de la lista = 6
# Indice 5
print('La lista original es: ', lista)
print(lista[0])
print(lista[1])
print(lista[2])
print(lista[3])
lista[4] = 'Maquina de guerra'
print(lista[4])
print(lista[5])
print('La lista modificada es: ', lista)

# 2 - tuplas 
# Creando una tupla estas no permiten modificar los elementos
tupla = ("Jose", 'Herrera', 63, True, 1.85)
# elementos de la tupla = 5
# Indice 4
print('La tupla original es: ',tupla)

# Al intentar modificar un elemento marca error
#tupla[4] = 'Maquina'         
print(tupla)                      
print('La tupla guardo en el indice 4 el elemento:', tupla[4])

tupla = ('Esta es una prueba de redefinicion')
print('La tupla redefinida es ahora:', tupla)


# 3 - Conjuntos (set) -> Se utilizan para guardar multiples datos en una sola variable.
# Las caracteristica propias de los 'set' es que no se puede acceder a los elementos
# desde un indice, tampoco almacena datos duplicados, son datos desordenados
# Se puede acceder a los elementos a traves de una estructura de control de bucle por iteracion
conjunto = {"Marcelo", 'Vasquez', 19, 10101999, True, 1.85}
print('V1 datos set: ', conjunto)
conjunto = {"Marcelo", 'Vasquez', 19, 10101999, True, 1.85, 'Marcelo', 19,10101999}
print('V2 datos set duplicados', conjunto )
 ##
 
 
 ##############################
 # 4 - Diccionarios (dict)
 # Almacenan datos en pares 'clave' : "valor"
 
diccionario = {  
     'nombre' : "Marcelo Vasquez",
     'Edad' : 19,
     'canal' : "QBS",
     'altura' : 1.70
 }

print('Diccionario completo ' ,diccionario)
print('Accediendo a elementos del diccionario> ', diccionario['nombre'], diccionario['Edad'])

# Creando un nuevo diccionario
personas = {
    'persona1' : {
        "nombre": "Ana",
    "edad": 28,
    "ciudad": "Madrid",
    "hobbies": ["leer", "viajar", "programar"]
    },
    'persona2' :{
        "nombre": "Jose",
        "edad": 22,
        "ciudad": "Barcelona",
        "hobbies": ["leer", "viajar", "programar"]
        }
        
    
}

# Acceder a un valor por su clave
print(personas["persona1"])  # Ana

# Agregar un nuevo par clave–valor
personas["profesion"] = "Ingeniera"

# Modificar un valor existente
personas["edad"] = 29

# Eliminar un elemento
del personas["ciudad"]

# Recorrer el diccionario
for clave, valor in personas.items():
    print(f"{clave}: {valor}")
    
    
dic = {"a": 1, "b": 2}

dic.keys()      # Devuelve todas las claves
dic.values()    # Devuelve todos los valores
dic.items()     # Devuelve pares (clave, valor)
dic.get("a")    # Devuelve el valor de "a" o None si no existe
dic.update({"c": 3})  # Agrega o actualiza elementos