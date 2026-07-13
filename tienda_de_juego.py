def buscar_codigo(codigo, juegos):
    codigo_normalizado = codigo.strip().upper()
    if codigo_normalizado in juegos:
        return codigo_normalizado
    return None


def stock_plataforma(plataforma, juegos, inventario):
    plat_buscar = plataforma.strip().lower()
    total_stock = 0
    
    for cod, datos in juegos.items():
        if datos[1].lower() == plat_buscar:
            datos_inv = inventario.get(cod, [0, 0])
            total_stock += datos_inv[1]
                
    print(f"El total de stock disponibles es: {total_stock}")


def busqueda_precio(p_min, p_max, juegos, inventario):
    resultados = []
    
    for cod, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        
        if p_min <= precio <= p_max and stock > 0:
            if cod in juegos:
                titulo = juegos[cod][0]
                resultados.append(f"{titulo}--{cod}")
                
    if resultados:
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")
    else:
        print("No hay juegos en ese rango de precios.")


def actualizar_precio(codigo, nuevo_precio, juegos, inventario):
    cod_validado = buscar_codigo(codigo, juegos)
    if cod_validado is None:
        return False
    
    inventario[cod_validado][0] = nuevo_precio
    return True


def eliminar_juego(codigo, juegos, inventario):
    cod_validado = buscar_codigo(codigo, juegos)
    if cod_validado is None:
        return False
    
    del juegos[cod_validado]
    del inventario[cod_validado]
    return True


def validar_codigo_registro(codigo, juegos):
    if not codigo or codigo.isspace():
        return False
    if codigo.strip().upper() in juegos:
        return False
    return True

def validar_titulo(titulo):
    return bool(titulo and not titulo.isspace())

def validar_plataforma(plataforma):
    return bool(plataforma and not plataforma.isspace())

def validar_genero(genero):
    return bool(genero and not genero.isspace())

def validar_clasificacion(clasificacion):
    return clasificacion in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    return multiplayer.strip().lower() in ['s', 'n']

def validar_editor(editor):
    return bool(editor and not editor.isspace())

def validar_precio(precio_str):
    try:
        val = int(precio_str)
        return val > 0
    except ValueError:
        return False

def validar_stock(stock_str):
    try:
        val = int(stock_str)
        return val >= 0
    except ValueError:
        return False


def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock, juegos, inventario):
    cod_normalizado = codigo.strip().upper()
    if cod_normalizado in juegos:
        return False
    
    mp_bool = True if multiplayer.strip().lower() == 's' else False
    
    juegos[cod_normalizado] = [titulo, plataforma, genero, clasificacion, mp_bool, editor]
    inventario[cod_normalizado] = [int(precio), int(stock)]
    return True


def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")

def leer_opcion():
    return input("Ingrese opción: ").strip()


def main():
    juegos = {
        'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
        'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
        'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
        'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
        'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
        'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
    }

    inventario = {
        'G001': [9990, 7],
        'G002': [19990, 0],
        'G003': [42990, 3],
        'G004': [14990, 5],
        'G005': [17990, 9],
        'G006': [39990, 2],
    }

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == '1':
            plat = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plat, juegos, inventario)

        elif opcion == '2':
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min < p_max:
                        break
                    else:
                        print("Debe ingresar valores enteros válidos (mínimo menor que máximo).")
                except ValueError:
                    print("Debe ingresar valores enteros")
            
            busqueda_precio(p_min, p_max, juegos, inventario)

        elif opcion == '3':
            while True:
                cod = input("Ingrese código del juego: ")
                
                while True:
                    np_str = input("Ingrese nuevo precio: ")
                    try:
                        nuevo_precio = int(np_str)
                        if nuevo_precio > 0:
                            break
                        print("El precio debe ser un número entero mayor que cero.")
                    except ValueError:
                        print("Debe ingresar un valor entero para el precio.")
                
                exito = actualizar_precio(cod, nuevo_precio, juegos, inventario)
                if exito:
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                
                resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp == 'n':
                    break

        elif opcion == '4':
            codigo = input("Ingrese código del juego: ")
            if not validar_codigo_registro(codigo, juegos):
                print("Error: Código inválido o ya existente.")
                continue

            titulo = input("Ingrese título: ")
            if not validar_titulo(titulo):
                print("Error: El título no puede estar vacío.")
                continue

            plataforma = input("Ingrese plataforma: ")
            if not validar_plataforma(plataforma):
                print("Error: La plataforma no puede estar vacía.")
                continue

            genero = input("Ingrese género: ")
            if not validar_genero(genero):
                print("Error: El género no puede estar vacío.")
                continue

            clasificacion = input("Ingrese clasificación: ")
            if not validar_clasificacion(clasificacion):
                print("Error: Clasificación inválida (Debe ser 'E', 'T' o 'M').")
                continue

            multiplayer = input("¿Es multiplayer? (s/n): ")
            if not validar_multiplayer(multiplayer):
                print("Error: Entrada inválida para multiplayer (s/n).")
                continue

            editor = input("Ingrese editor: ")
            if not validar_editor(editor):
                print("Error: El editor no puede estar vacío.")
                continue

            precio_str = input("Ingrese precio: ")
            if not validar_precio(precio_str):
                print("Error: El precio debe ser un entero mayor que cero.")
                continue

            stock_str = input("Ingrese stock: ")
            if not validar_stock(stock_str):
                print("Error: El stock debe ser un entero mayor o igual a cero.")
                continue

            resultado = agregar_juego(
                codigo, titulo, plataforma, genero, clasificacion, 
                multiplayer, editor, precio_str, stock_str, juegos, inventario
            )
            
            if resultado:
                print("Juego agregado")
            else:
                print("El código ya existe")

        elif opcion == '5':
            cod = input("Ingrese código del juego a eliminar: ")
            if eliminar_juego(cod, juegos, inventario):
                print("Juego eliminado")
            else:
                print("El código no existe")

        elif opcion == '6':
            print("Programa finalizado.")
            print("Gracias ocupar mi programa, que tenga un lindo día estimado/a. :)")
            break

        else:
            print("Debe seleccionar una opción válida")


if __name__ == "__main__":
    main()