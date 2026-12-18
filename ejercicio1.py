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

def validar_codigo(codigo):
    return codigo.strip() != ""

def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_categoria(categoria):
    return categoria.strip() != ""

def validar_subcategoria(subcategoria):
    return subcategoria.strip() != ""

def validar_marca(marca):
    return marca.strip() != ""

def validar_pais_origen(paisOrigen):
    return paisOrigen.strip() != ""

def validar_es_electrica(esElectrica):
    return esElectrica == "s" or esElectrica == "n"

def validar_precio(precio):
    return precio > 0 

def validar_unidades(unidades):
    return unidades >= 0 

herramientas = {
    'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
    'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
    'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
    'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
    'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
    'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
}
bodega = {
    'H001': [89990, 8],
    'H002': [12990, 15],
    'H003': [149990, 3],
    'H004': [199990, 0],
    'H005': [34990, 6],
    'H006': [79990, 4]
}
opcion = 0

while opcion != 6 :
    mostrar_menu()
    opcion = leer_opciones()

    if opcion == 1:
        categoriaIngresada = input("Ingrese categoria a consultar: ")
        unidades_categoria(herramientas, bodega, categoriaIngresada)
    
    elif opcion == 2:
        preciosValidos = False
        while not preciosValidos:
            try: 
                preciosMinimo = int(input("Ingrese precio minimo: "))
                preciosMaximo = int(input("Ingrese precio maximo: "))
                if preciosMinimo < 0 or preciosMaximo < 0 or preciosMinimo > preciosMaximo:
                    print("El precio minimo debe ser mayor o igual a cero y menor o igual al precio maximo")
                else:
                    preciosValidos = True
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(herramientas, bodega, preciosMinimo, preciosMaximo)
    
    elif opcion == 3:
        respuestaOtro = "s"
        while respuestaOtro == "s":
            codigoIngresado = input("Ingrese codigo de la herramienta: ").upper()
            try:
                nuevoPrecio = int(input("Ingrese nuevo precio: "))
                if nuevoPrecio <= 0 :
                    print("EL nuevo precio deebe ser un entero mayor que cero")
                elif actualizar_precio(bodega, codigoIngresado, nuevoPrecio):
                    print("Precio actualizado")
                else:
                    print("El codigo no existe")
            except ValueError:
                print("Debe ingresar un valor entero")
            respuestaOtro = input("¿Desea actualizar otro precio (s/n)?: ").lower()
            while respuestaOtro != "s" and respuestaOtro != "n":
                respuestaOtro = input("¿Desea actualizar otro precio (s/n)?: ").lower()
    
    elif opcion == 4:
        codigoNuevo = input("Ingrese código de la herramienta: ").upper()
        nombreNuevo = input("Ingrese nombre: ")
        categoriaNueva = input("Ingrese categoría: ")
        subcategoriaNueva = input("Ingrese subcategoría: ")
        marcaNueva = input("Ingrese marca: ")
        paisNuevo = input("Ingrese país de origen: ")
        esElectricaNueva = input("¿Es eléctrica? (s/n): ").lower()
        precioTexto = input("Ingrese precio: ")
        unidadesTexto = input("Ingrese unidades: ")

        try:
            precioNuevo = int(precioTexto)
            unidadesNuevas = int(unidadesTexto)

            if not validar_codigo(codigoNuevo):
                print("Error: el código no puede estar vacío")
            elif not validar_nombre(nombreNuevo):
                print("Error: el nombre no puede estar vacío")
            elif not validar_categoria(categoriaNueva):
                print("Error: la categoría no puede estar vacía")
            elif not validar_subcategoria(subcategoriaNueva):
                print("Error: la subcategoría no puede estar vacía")
            elif not validar_marca(marcaNueva):
                print("Error: la marca no puede estar vacía")
            elif not validar_pais_origen(paisNuevo):
                print("Error: el país de origen no puede estar vacío")
            elif not validar_es_electrica(esElectricaNueva):
                print("Error: debe ingresar 's' o 'n' en eléctrica")
            elif not validar_precio(precioNuevo):
                print("Error: el precio debe ser mayor que cero")
            elif not validar_unidades(unidadesNuevas):
                print("Error: las unidades deben ser mayor o igual a cero")
            else:
                esElectricaBooleano = esElectricaNueva == "s"
                if agregar_herramienta(herramientas, bodega, codigoNuevo,
                                       nombreNuevo, categoriaNueva,
                                       subcategoriaNueva, marcaNueva,
                                       paisNuevo, esElectricaBooleano,
                                       precioNuevo, unidadesNuevas):
                    print("Herramienta agregada")
                else:
                    print("El código ya existe")
        except ValueError:
            print("Error: precio y unidades deben ser números enteros")

    elif opcion == 5:
        codigoEliminar = input("Ingrese código de la herramienta a eliminar: ").upper()
        if eliminar_herramienta(herramientas, bodega, codigoEliminar):
            print("Herramienta eliminada")
        else:
            print("El código no existe")

    elif opcion == 6:
        print("Programa finalizado.")
