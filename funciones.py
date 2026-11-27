import random


def leer_archivo_csv(ruta: str) -> str | None:
    """Lee el archivo indicado por ruta y retorna su texto o None si falla."""
    try:
        with open(ruta, 'r', encoding='utf-8') as archivo:
            datos = archivo.read()
    except OSError:
        datos = None
    return datos


def parsear_csv(datos: str) -> list[dict]:
    """Recibe texto CSV valido y retorna una lista de diccionarios de libros."""
    lineas = datos.strip().split('\n')
    claves = lineas.pop(0).split(',')
    libros = []
    for i in range(len(lineas)):
        valores = lineas[i].split(',')
        libro = {}
        for j in range(len(claves)):
            valor = valores[j]
            if claves[j] in ('anio', 'stock', 'cantidad_prestamos'):
                valor = int(valor)
            libro.update({claves[j]: valor})
        libros.append(libro)
    return libros


def guardar_libros(libros: list[dict], ruta: str) -> bool:
    """Recibe catalogo y ruta, escribe el CSV y retorna si pudo guardarlo."""
    claves = ['isbn', 'titulo', 'autor', 'genero', 'anio', 'stock', 'cantidad_prestamos']
    datos = ','.join(claves) + '\n'
    for libro in libros:
        valores = []
        for clave in claves:
            valores.append(str(libro[clave]))
        datos += ','.join(valores) + '\n'
    try:
        with open(ruta, 'w', encoding='utf-8') as archivo:
            archivo.write(datos)
        guardado = True
    except OSError:
        guardado = False
    return guardado


def validar_entero(texto: str) -> bool:
    """Recibe una cadena y retorna True si contiene solo digitos ASCII."""
    valido = len(texto) > 0
    for caracter in texto:
        if caracter < '0' or caracter > '9':
            valido = False
            break
    return valido


def pedir_entero(mensaje: str, minimo: int) -> int:
    """Solicita un entero mayor o igual al minimo y retorna el valor valido."""
    while True:
        texto = input(mensaje).strip()
        if validar_entero(texto) and int(texto) >= minimo:
            return int(texto)
        print('Ingrese un entero mayor o igual a', minimo)


def pedir_texto(mensaje: str) -> str:
    """Solicita texto de 3 a 50 caracteres sin comas y retorna texto limpio."""
    while True:
        texto = input(mensaje).strip()
        if 3 <= len(texto) <= 50 and ',' not in texto:
            return texto
        print('Ingrese entre 3 y 50 caracteres, sin comas.')


def pedir_genero(generos: list[str]) -> str:
    """Recibe generos permitidos y retorna el genero elegido, normalizado."""
    while True:
        print('Generos:', ', '.join(generos))
        texto = input('Genero: ').strip().lower()
        for genero in generos:
            if texto == genero.lower():
                return genero
        print('Genero invalido.')


def buscar_libro(libros: list[dict], isbn: str) -> int | None:
    """Busca un ISBN y retorna su indice o None si no existe."""
    resultado = None
    for i in range(len(libros)):
        if libros[i]['isbn'] == isbn:
            resultado = i
            break
    return resultado


def generar_isbn(libros: list[dict]) -> str:
    """Recibe el catalogo y retorna un ISBN aleatorio unico de 13 digitos."""
    while True:
        isbn = ''
        for cantidad in (3, 1, 2, 6, 1):
            if isbn != '':
                isbn += '-'
            for i in range(cantidad):
                isbn += str(random.randint(0, 9))
        if buscar_libro(libros, isbn) is None:
            return isbn


def alta_libro(libros: list[dict], generos: list[str]) -> dict:
    """Solicita datos validos y retorna un nuevo libro con cero prestamos."""
    titulo = pedir_texto('Titulo: ')
    autor = pedir_texto('Autor: ')
    genero = pedir_genero(generos)
    anio = pedir_entero('Anio: ', 1501)
    stock = pedir_entero('Stock: ', 0)
    return {'isbn': generar_isbn(libros), 'titulo': titulo, 'autor': autor,
            'genero': genero, 'anio': anio, 'stock': stock, 'cantidad_prestamos': 0}


def mostrar_libros(libros: list[dict]) -> None:
    """Recibe el catalogo y muestra cada clave y valor sin modificarlo."""
    for libro in libros:
        for clave in libro.keys():
            print(clave, ':', libro[clave])
        print('-' * 35)


def registrar_movimiento(libros: list[dict]) -> bool:
    """Solicita ISBN y movimiento; modifica el catalogo y retorna si hubo cambio."""
    mostrar_libros(libros)
    indice = buscar_libro(libros, input('ISBN: ').strip())
    if indice is None:
        print('ISBN inexistente.')
        return False
    libro = libros[indice]
    opcion = input('1. Prestamo / 2. Devolucion: ').strip()
    if opcion == '1':
        if libro['stock'] == 0:
            print('No hay stock.')
            return False
        libro['stock'] -= 1
        libro['cantidad_prestamos'] += 1
        return True
    elif opcion == '2':
        libro['stock'] += 1
        return True
    print('Opcion invalida.')
    return False


def calcular_estadisticas(libros: list[dict], generos: list[str], anio_actual: int) -> dict:
    """Recibe catalogo, generos y anio actual; retorna las cinco estadisticas."""
    if len(libros) == 0:
        return {}
    prestamos_genero = {}
    for genero in generos:
        prestamos_genero[genero] = 0
    mas_solicitado = libros[0]
    nunca_prestados = 0
    sin_stock = 0
    antiguedad = 0
    for libro in libros:
        prestamos = libro['cantidad_prestamos']
        if prestamos > mas_solicitado['cantidad_prestamos']:
            mas_solicitado = libro
        prestamos_genero[libro['genero']] += prestamos
        if prestamos == 0:
            nunca_prestados += 1
        if libro['stock'] == 0:
            sin_stock += 1
        antiguedad += anio_actual - libro['anio']
    mayor_genero = generos[0]
    for genero in generos:
        if prestamos_genero[genero] > prestamos_genero[mayor_genero]:
            mayor_genero = genero
    return {'Libro mas solicitado': mas_solicitado['titulo'],
            'Genero con mas prestamos': mayor_genero,
            'Porcentaje nunca prestados': nunca_prestados * 100 / len(libros),
            'Libros sin stock': sin_stock,
            'Promedio de antiguedad': antiguedad / len(libros)}


def ordenar_libros(libros: list[dict], clave: str, sentido: str) -> None:
    """Ordena el catalogo por clave en sentido asc o desc mediante intercambios."""
    for i in range(len(libros) - 1):
        for j in range(i + 1, len(libros)):
            a = libros[i][clave]
            b = libros[j][clave]
            if clave != 'anio':
                a = a.lower()
                b = b.lower()
            if (sentido == 'asc' and a > b) or (sentido == 'desc' and a < b):
                aux = libros[i]
                libros[i] = libros[j]
                libros[j] = aux
