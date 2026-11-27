from funciones import leer_archivo_csv
from funciones import parsear_csv
from funciones import alta_libro
from funciones import guardar_libros
from funciones import registrar_movimiento
from funciones import calcular_estadisticas
from funciones import ordenar_libros
from funciones import mostrar_libros

ruta = 'libros.csv'
generos = ['Ciencia ficcion', 'Thriller', 'Clasicos', 'Fantasia', 'Historia']
anio_actual = 2026
datos = leer_archivo_csv(ruta)

if datos is None:
    print('No se pudo leer el archivo libros.csv.')
else:
    libros = parsear_csv(datos)
    opcion = ''
    while opcion != '5':
        print('\n--- BIBLIOTECA ---')
        print('1. Alta de libro')
        print('2. Registrar prestamo o devolucion')
        print('3. Consultar estadisticas')
        print('4. Mostrar catalogo ordenado')
        print('5. Salir')
        opcion = input('Opcion: ').strip()

        if opcion == '1':
            libros.append(alta_libro(libros, generos))
            if guardar_libros(libros, ruta):
                print('Libro agregado.')
            else:
                libros.pop()
                print('No se pudo guardar el libro.')
        elif opcion == '2':
            if registrar_movimiento(libros):
                if guardar_libros(libros, ruta):
                    print('Movimiento registrado.')
                else:
                    print('Error al guardar. El cambio permanece en memoria.')
        elif opcion == '3':
            estadisticas = calcular_estadisticas(libros, generos, anio_actual)
            if len(estadisticas) == 0:
                print('Catalogo vacio.')
            else:
                for clave in estadisticas.keys():
                    print(clave, ':', estadisticas[clave])
        elif opcion == '4':
            clave = input('Criterio (titulo/anio/genero): ').strip().lower()
            if clave == 'año':
                clave = 'anio'
            sentido = input('Sentido (asc/desc): ').strip().lower()
            if clave in ('titulo', 'anio', 'genero') and sentido in ('asc', 'desc'):
                ordenar_libros(libros, clave, sentido)
                mostrar_libros(libros)
            else:
                print('Criterio o sentido invalido.')
        elif opcion == '5':
            print('Fin del programa.')
        else:
            print('Opcion invalida.')
