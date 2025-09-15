import sys
import App.logic as logic


def new_logic():
    """
        Se crea una instancia del controlador
    """
    control = logic.new_logic()
    return control

def print_menu():
    print("Bienvenido")
    print("1- Cargar información")
    print("2- Ejecutar Requerimiento 1")
    print("3- Ejecutar Requerimiento 2")
    print("4- Ejecutar Requerimiento 3")
    print("5- Ejecutar Requerimiento 4")
    print("6- Ejecutar Requerimiento 5")
    print("7- Ejecutar Requerimiento 6")
    print("8- Ejecutar Requerimiento 7")
    print("9- Ejecutar Requerimiento 8 (Bono)")
    print("0- Salir")

def load_data(control):
    """
    Carga los datos
    """
    data = logic.load_data(control, 'taxis-large.csv', 'nyc-neighborhoods.csv')
    return data


def print_data(control, id):
    """
        Función que imprime un dato dado su ID
    """
    print(f"Info del dato con ID '{id}':")
    data = logic.get_data(control, id)
    
    print(f"Data: {data}")
    

def print_req_1(control):
    """
        Función que imprime la solución del Requerimiento 1 en consola
    """
    print("Requerimiento 1  ---")
    qt_pasajeros = input("Cantidad de pasajeros: ")
    time_t, info = logic.req_1(control, qt_pasajeros)
    print(f"Trayectos hechos: {info[0]}\nTiempo promedio por viaje: {info[1]} minutos\n" \
            f"Coste promedio por viaje: ${info[2]}\nDistancia promedio por viaje: {info[3]} millas\nPromedio gastado en peajes: ${info[4]}\n" \
              f"Método de pago más utilizado: {info[5]}\nPromedio de propina dada: ${info[6]}\n")
    
    print(f'Tiempo transcurrido: {time_t} [ms]\n')


def print_req_2(control):
    """
        Función que imprime la solución del Requerimiento 2 en consola
    """
    
    metodo_pago = input("Ingrese el método de pago (CREDIT_CARD, CASH, etc): ")
    resultados = logic.req_2(control, metodo_pago)
    
    print("Tiempo de ejecución (ms):", resultados["tiempo_ejecucion"])
    print("Número de trayectos:", resultados["num_trayectos"])
    print("Tiempo promedio (minutos):", resultados["tiempo_promedio"])
    print("Costo promedio (USD):", resultados["costo_promedio"])
    print("Distancia promedio (millas):", resultados["distancia_promedio"])
    print("Peajes promedio (USD):", resultados["costo_peajes_promedio"])
    print("Propinas promedio (USD):", resultados["propinas_promedio"])
    print("Pasajeros más frecuente:", resultados["pasajeros_mas_frecuente"])
    print("Fecha final más frecuente:", resultados["fecha_final_mas_frecuente"])


def print_req_3(control):
    """
        Función que imprime la solución del Requerimiento 3 en consola
    """
    print('Requerimiento 3 ---')
    valor_min = input('Introduzca el coste total minimo del trayecto: ')
    valor_max = input('Introduzca el coste total máximo del trayecto: ')
    tiempo, total_trayectos, tiempo_promedio, precio_promedio, peajes_promedio, propina_promedio, pasa, fecha = logic.req_3(control, valor_min, valor_max)
    
    print('\nTotal de trayectos que cumplieron los filtros de precio: ' + str(total_trayectos))
    print('Tiempo promedio: ' + str(tiempo_promedio) + ' minutos')
    print('Coste total promedio: $' + str(precio_promedio))
    print('Total pagado en peajes: $' + str(peajes_promedio))
    print('Propina promedio: $' + str(propina_promedio))
    print('Número y cantidad de pasajeros más fecuente: ' + pasa)
    print('Fecha de finalización de trayecto más fecuente: ' + fecha)
    
    print(f'Tiempo transcurrido: {tiempo} [ms]\n')


def print_req_4(control):
    """
        Función que imprime la solución del Requerimiento 4 en consola
    """
    print("Requerimiento 4  ---")
    filtro_costo = input("Filtro costo ('MAYOR' O 'MENOR'): ")
    fecha_inicial = input("Fecha inicial (YYYY-MM-DD): ")
    fecha_final = input("Fecha final (YYYY-MM-DD): ")
    time_t, filtro_costo, t_tray, info = logic.req_4(control, filtro_costo, fecha_inicial, fecha_final)
    
    print(f'Número de trayectos que cumplieron el filtro de fechas: {t_tray}\n'\
            f'Pareja de vecindarios con {filtro_costo.lower()} coste en promedio: ${info[0]}-{info[1]}\n'\
                'Info entre ambos barrios:\n'\
                    f'Distancia promedio: {info[2]} millas\n'\
                        f'Tiempo promedio: {info[3]} minutos\n'\
                            f'Coste promedio: ${info[4]}\n'\
                                f'Total de trayectos: {info[5]}\n')
    
    print(f'Tiempo transcurrido: {time_t} [ms]\n')


def print_req_5(control):
    """
        Función que imprime la solución del Requerimiento 5 en consola
    """
    print("Requerimiento 5  ---")
    filtro_costo = input("Filtro costo ('MAYOR' O 'MENOR'): ")
    fecha_inicial = input("Fecha inicial (YYYY-MM-DD): ")
    fecha_final = input("Fecha final (YYYY-MM-DD): ")
    time_t, filtro_costo, t_tray, info = logic.req_5(control, filtro_costo, fecha_inicial, fecha_final)
    
    print(f'Número de trayectos que cumplieron el filtro de fechas: {t_tray}\n'\
            f'Franja horaria con {filtro_costo.lower()} coste en promedio: {info[0]}\n'\
                'Info de la franja horaria:\n'\
                    f'Total de trayectos: {info[1]}\n'\
                        f'Distancia promedio: {info[2]} millas\n'\
                            f'Tiempo promedio: {info[3]} minutos\n'\
                                f'Cantidad promedio de pasajeros transportados: {info[4]}\n'\
                                    f'Costo total del trayecto con mayor costo: ${info[5][0]}\n'\
                                        f'Costo total del trayecto con menor costo: ${info[5][1]}\n')
    
    print(f'Tiempo transcurrido: {time_t} [ms]\n')


def print_req_6(control):
    """
        Función que imprime la solución del Requerimiento 6 en consola
    """
    print("Requerimiento 5  ---")
    barrio = input("Barrio a buscar: ").title()
    fecha_inicial = input("Fecha inicial (YYYY-MM-DD): ")
    fecha_final = input("Fecha final (YYYY-MM-DD): ")
    time_t, total_filtro, distancia, tiempo, barrio_mas, m_pago_return = logic.req_6(control, barrio, fecha_inicial, fecha_final)
    
    print(f'Número de trayectos que salieron del barrio \'{barrio}\': {total_filtro}\n'\
            f'Distancia promedio: {distancia} millas\n'\
                f'Duración promedio: {tiempo} minutos\n'\
                    f'Barrio más elegido como destino: {barrio_mas}\n')
    
    for key, value in m_pago_return.items():
        n_tray, precio, mas_usado, mas_pago, tiempo_p = value
        print(f'Para el método de pago {key}, se sabe que: \n'\
                f'Se hicieron {n_tray} trayectos.\t El costo promedio de un trayecto es: ${precio}.\t'\
                    f'{'Fue' if mas_usado else 'No fue'} el método de pago más usado.\n'\
                        f'{'Fue' if mas_pago else 'No fue'} el método de pago que más recaudó.\tEn promedio, un trayecto se demoró {tiempo_p} minutos.\n')
    
    print(f'Tiempo transcurrido: {time_t} [ms]\n')


def print_req_7(control):
    """
        Función que imprime la solución del Requerimiento 7 en consola
    """
    # TODO: Imprimir el resultado del requerimiento 7
    pass


def print_req_8(control):
    """
        Función que imprime la solución del Requerimiento 8 en consola
    """
    # TODO: Imprimir el resultado del requerimiento 8
    pass


# Se crea la lógica asociado a la vista
control = new_logic()

# main del ejercicio
def main():
    """
    Menu principal
    """
    working = True
    #ciclo del menu
    while working:
        print_menu()
        inputs = input('Seleccione una opción para continuar\n')
        if int(inputs) == 1:
            print("Cargando información de los archivos ....\n")
            data = load_data(control)
        elif int(inputs) == 2:
            print_req_1(control)

        elif int(inputs) == 3:
            print_req_2(control)

        elif int(inputs) == 4:
            print_req_3(control)

        elif int(inputs) == 5:
            print_req_4(control)

        elif int(inputs) == 6:
            print_req_5(control)

        elif int(inputs) == 7:
            print_req_6(control)

        elif int(inputs) == 8:
            print_req_7(control)

        elif int(inputs) == 9:
            print_req_8(control)

        elif int(inputs) == 0:
            working = False
            print("\nGracias por utilizar el programa") 
        else:
            print("Opción errónea, vuelva a elegir.\n")
    sys.exit(0)
