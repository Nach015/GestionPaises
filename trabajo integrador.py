import csv  #Importa el módulo csv de Python, que sirve para leer y escribir archivos CSV 

def leer_paises(ruta_archivo): #Función  que recibe como parámetro el archivo csv con los paises
    
    paises = []     #lista vacía donde se van a ir guardando los países leídos del CSV, uno por uno.
    try:
        with open(ruta_archivo, encoding='utf-8') as archivo: #abre el archivo y asegura que se lean bien los acentos y caracteres especiales.
           
            lector = csv.DictReader(archivo) #crea un lector de CSV que convierte cada fila del archivo en un diccionario.
            for fila in lector:
              
                pais = {
                    "nombre": fila["nombre"],                      # Convierte poblacion y superficie a enteros y guarda el nombre y el continente tal cual.
                    "poblacion": int(fila["poblacion"]),           # Si estos no son convertibles, se lanzará ValueError y caerá al except general. 
                    "superficie": int(fila["superficie"]),         #Se crea un nuevo diccionario con los datos del país
                    "continente": fila["continente"]
                }
                
                paises.append(pais) # Agregar el país válido a la lista
    except FileNotFoundError:
        
        print("⚠️ Error: no se encontró el archivo CSV.")  # Mensaje claro si el archivo no existe
    except Exception as e:   # Captura cualquier error general ocurrido durante la lectura del archivo 
                             # y muestra el mensaje del error sin detener el programa.
        
        print(f"⚠️ Error al leer el archivo: {e}")  
    return paises #Devuelve la lista completa de países ya cargados en memoria.


def buscar_pais(paises, nombre_busqueda): #Se piden dos datos de entrada
                                     # "paises"= la lista de diccionarios con los países (la que devolvió leer_paises())
                                     #"nombre_busqueda": el texto que el usuario escribió para buscar (por ejemplo, "ar" o "Japón").
    
    resultados = [] #se crea una lista vacía donde se van a guardar los países que coincidan con la búsqueda.
    nombre_busqueda = nombre_busqueda.lower()  
    for pais in paises:
        # Comparación parcial: si el término está dentro del nombre del país
        if nombre_busqueda in pais["nombre"].lower():
            resultados.append(pais)  #Agrega paises que coincidan con la busqueda
    return resultados


def filtrar_por_continente(paises, continente): # Esta función recibe:
    # - paises: una lista de diccionarios, donde cada diccionario representa un país.
    # - continente: el nombre del continente que el usuario quiere buscar.
    # Devuelve una nueva lista con todos los países que pertenecen a ese continente.

    continente = continente.lower()  

    resultado = []  
    # Crea una lista vacía donde se irán guardando los países que cumplan la condición.

    for p in paises:   # En cada vuelta, la variable 'p' representa un país (un diccionario).

        if p["continente"].lower() == continente:  

            resultado.append(p)  # Si el país pertenece al continente buscado, se agrega a la lista 'resultado'.

    return resultado  
    # Devuelve la lista con todos los países encontrados que pertenecen al continente.

def filtrar_por_poblacion(paises, min_pob, max_pob): # Esta función recibe:
    # - paises: una lista de diccionarios con la información de los países.
    # - min_pob: la población mínima que el usuario quiere filtrar.
    # - max_pob: la población máxima que el usuario quiere filtrar.

    resultado = []  
    # Se crea una lista vacía para guardar los países que cumplan la condición.

    for p in paises:  
        # Recorre todos los países de la lista uno por uno y en cada iteración, 'p' es un diccionario que representa un país.

        if min_pob <= p["poblacion"] <= max_pob:  
            # Verifica si la población del país está dentro del rango (entre min_pob y max_pob).
            # Si la condición se cumple, el país es válido para el filtro.

            resultado.append(p)  
            # Agrega el país a la lista 'resultado'.

    return resultado  
    # Devuelve la lista con todos los países que cumplen el filtro de población.

def filtrar_por_superficie(paises, min_sup, max_sup):
    # Esta función recibe:
    # - paises: lista de diccionarios, cada uno representando un país.
    # - min_sup: superficie mínima (en km²) 
    # - max_sup: superficie máxima (en km²)
  

    resultado = []
    # Se crea una lista vacía donde se guardarán los países que cumplan la condición.

    for p in paises:
        # Recorre todos los países de la lista, uno por uno.

        if min_sup <= p["superficie"] <= max_sup:
            # Verifica si la superficie del país está dentro del rango especificado.
            # Si el valor está entre 'min_sup' y 'max_sup', el país cumple la condición.

            resultado.append(p)
            # El país se agrega a la lista de resultados.

    return resultado
    # Devuelve la lista con todos los países filtrados por superficie.


def ordenar_paises(paises, clave, descendente=False): # Esta función recibe:
    # - paises: una lista de diccionarios (cada diccionario representa un país).
    # - clave: el campo por el cual se quiere ordenar (por ejemplo: "nombre", "poblacion" o "superficie").
    # - descendente: un valor booleano (True o False) que indica si el orden debe ser descendente o ascendente.

    paises_ordenados = sorted(paises, key=lambda p: p[clave], reverse=descendente)
    # 'sorted()' No modifica la lista original, sino que crea una copia ordenada.

    # El parámetro 'key' dice qué valor usar para comparar los elementos al ordenar.
    # En este caso usamos una "función lambda"  que toma cada país 'p'y devuelve el valor del campo indicado por la variable 'clave'.
    
    # Ejemplo: si clave == "poblacion", entonces la lambda devuelve p["poblacion"].
    # De esa forma, Python sabe que debe ordenar los países según su población.
    
    # El parámetro 'reverse' define la dirección del orden:
    # - Si reverse=False (valor por defecto), ordena de menor a mayor (o de A a Z).
    # - Si reverse=True, ordena de mayor a menor (o de Z a A).

    return paises_ordenados
    # Devuelve la lista de países ya ordenada.

def estadisticas(paises):

# Calcula estadísticas generales sobre los países.
# Muestra:
#- País con mayor y menor población
#- Promedio de población y superficie
#- Cantidad de países por continente
    
    if not paises:
        print("No hay datos cargados.")
        return

   
    # Buscar país con mayor y menor población 
   
    pais_mayor_pob = paises[0]
    pais_menor_pob = paises[0]

    # Recorremos toda la lista comparando la población de cada país.
    for pais in paises:
        # Si este país tiene más población que el actual "mayor", se reemplaza.
        if pais["poblacion"] > pais_mayor_pob["poblacion"]:
            pais_mayor_pob = pais

        # Si este país tiene menos población que el actual "menor", se reemplaza.
        if pais["poblacion"] < pais_menor_pob["poblacion"]:
            pais_menor_pob = pais

    
    # Calcular promedios de población y superficie 
    
    suma_poblacion = 0
    for pais in paises:
        suma_poblacion += pais["poblacion"]
    promedio_pob = suma_poblacion / len(paises)

    suma_superficie = 0
    for pais in paises:
        suma_superficie += pais["superficie"]
    promedio_sup = suma_superficie / len(paises)

    # Contar cantidad de países por continente
  
    continentes = {}
    for pais in paises:
        cont = pais["continente"]
        # Si el continente ya existe en el diccionario, sumamos 1.
        # Si no existe, lo creamos con valor inicial 1.
        if cont in continentes:
            continentes[cont] += 1
        else:
            continentes[cont] = 1

    
    # Imprimir los resultados por pantalla
 
    print(f"País con mayor población: {pais_mayor_pob['nombre']} ({pais_mayor_pob['poblacion']:,})")
    print(f"País con menor población: {pais_menor_pob['nombre']} ({pais_menor_pob['poblacion']:,})")
    print(f"Promedio de población: {promedio_pob:,.0f}") #Funcion para que no muestre numeros con decimales 
    print(f"Promedio de superficie: {promedio_sup:,.0f} km²")
    print("\n Cantidad de países por continente:")
    for cont, cant in continentes.items():
        print(f"- {cont}: {cant}")

def mostrar_paises(lista):
    #Imprime una lista de países en una línea por país y con formato legible.
    if not lista:
        print("⚠️ No se encontraron países.")
        return
    for pais in lista:
        # Formato con separadores de miles y etiqueta de unidades
        print(f"- {pais['nombre']} | Pob: {pais['poblacion']:,} | Sup: {pais['superficie']:,} km² | Cont: {pais['continente']}")


def main():
    # Cargar los datos desde el CSV 'paises.csv'
    paises = leer_paises("paises.csv")
    if not paises:
        # Si no hay datos válidos, finalizar
        return

    # Bucle principal del menú de consola
    while True:
        print("\n🌍 MENÚ PRINCIPAL")
        print("1. Buscar país por nombre")
        print("2. Filtrar por continente")
        print("3. Filtrar por rango de población")
        print("4. Filtrar por rango de superficie")
        print("5. Ordenar países")
        print("6. Mostrar estadísticas")
        print("7. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Ingrese nombre o parte del nombre: ")
            mostrar_paises(buscar_pais(paises, nombre))

        elif opcion == "2":
            cont = input("Ingrese continente: ")
            mostrar_paises(filtrar_por_continente(paises, cont))

        elif opcion == "3":
            try:
                min_p = int(input("Población mínima: "))
                max_p = int(input("Población máxima: "))
                mostrar_paises(filtrar_por_poblacion(paises, min_p, max_p))
            except ValueError:
                # Validación simple: si no son enteros, avisar y volver al menú
                print("Ingrese solo números.")

        elif opcion == "4":
            try:
                min_s = int(input("Superficie mínima: "))
                max_s = int(input("Superficie máxima: "))
                mostrar_paises(filtrar_por_superficie(paises, min_s, max_s))
            except ValueError:
                print("⚠️ Ingrese solo números.")

        elif opcion == "5":
            print("Opciones: nombre / poblacion / superficie")
            clave = input("Ingrese campo: ").lower()
            orden = input("¿Descendente? (s/n): ").lower() == "s"
            mostrar_paises(ordenar_paises(paises, clave, orden))

        elif opcion == "6":
            estadisticas(paises)

        elif opcion == "7":
            print("👋 Programa finalizado.")
            break

        else:
            print("⚠️ Opción inválida.")


# Este condicional se usa para que el código dentro de él
# solo se ejecute cuando el archivo se ejecuta directamente,
# y no cuando se importa como un módulo desde otro script.
if __name__ == "__main__":
    main()