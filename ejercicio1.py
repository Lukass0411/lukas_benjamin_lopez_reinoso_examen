def mostrar_menu():
    print('''
    =========MENÚ PRINCIPAL ==========
    1. UNIDADES POR CATEGOÍAS
    2. BUSQUEDA DE HERRAMIENTAS POR RANGO DE PRECIO
    3. ACTUALIZAR PRECIO DE HERRAMIENTA
    4. AGREGAR HERRAMIENTAS
    5. ELIMINAR HERRAMIENTAS
    6. SALIR
    ===================================
    ''')

def leer_opciones():
    try:
        opcionLeida= int(input("Ingrese opción: "))
        if opcionLeida < 1 or opcionLeida > 6:
            print("Debe seleccionar una opcion valida")
            return 0
        return opcionLeida
    except ValueError:
        print("Debe seleccionar una opcion valida")
        return 0 

def buscar_codigo(diccionario, codigo):
    for claveActual in diccionario:
        if claveActual== codigo:
            return True
    return False

def unidades_categoria(herramientas, bodega, categoria):
    totalUnidades= 0 
    for codigoActual in herramientas:
        if herramientas[codigoActual][1].lowe() == categoria.lower():
            totalUnidades = totalUnidades + bodega[codigoActual][1]
        print("El total de unidades disponibles es: ", totalUnidades)

def busqueda_precio(herramientas, bodega, p_min, p_max):
    listaEncontradas = []
    for codigoActual in bodega:
        precioActual = bodega[codigoActual][0]
        unidadesActuales = bodega[codigoActual][1]
        if precioActual >= p_min and precioActual<= p_max and unidadesActuales != 0:
            nombreActual = herramientas[codigoActual][0]
            listaEncontradas.append( nombreActual + "--" + codigoActual)
    listaEncontradas.sort()
    if len(listaEncontradas) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        print("Las herramientas encontradas son: ", listaEncontradas)

def actualizar_precio(bodega, codigo, nuevo_precio):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevo_precio
        return True
    return False

def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria,
                        subcategoria, marca, pais_origen, es_electrica,
                        precio, unidades):
    if buscar_codigo(herramientas, codigo):
        return False
    herramientas[codigo] = [nombre, categoria, subcategoria, marca,
                            pais_origen, es_electrica]
    bodega[codigo] = [precio, unidades]
    return True

def eliminar_herramienta(herramientas, bodega, codigo):
    if buscar_codigo(herramientas, codigo):
        herramientas.pop(codigo)
        bodega.pop(codigo)
        return True
    return False
