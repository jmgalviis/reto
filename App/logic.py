import time
import os
import csv

csv.field_size_limit(2147483647)

from DataStructures.List import array_list as lt
from DataStructures.Stack import stack as st
from DataStructures.Queue import queue as q

data_dir = os.path.dirname(os.path.realpath('__file__')) + 'Challenge-1'

def new_logic():
    """
    Crea el catalogo para almacenar las estructuras de datos
    """
    catalog = {
        "taxis": None
    }
    
    catalog['taxis'] = lt.new_list()
    return catalog


# Funciones para la carga de datos

def load_data(catalog, filename):
    """
    Carga los datos del reto
    """
    filename = data_dir + filename
    input_file = csv.DictReader(open(filename, encoding='utf-8'))
    for line in input_file:
        lt.add_last(catalog['taxis'], line)
    return lt.size(catalog['taxis'])

# Funciones de consulta sobre el catálogo

def get_data(catalog, id):
    """
    Retorna un dato por su ID.
    """
    #TODO: Consulta en las Llamar la función del modelo para obtener un dato
    pass


def req_1(catalog, qt_pasajeros:str):
    """
    Retorna el resultado del requerimiento 1
    """
    start_time = get_time()
    
    taxis = catalog['taxis']
    n_tray = 0
    tiempo_prom = 0
    coste_prom = 0
    dist_prom = 0
    peaje_prom = 0
    met_pago = {}
    propina_prom = 0
    for i in range(lt.size(taxis)):
        taxi = lt.get_element(taxis, i)
        if taxi['passenger_count'] == qt_pasajeros:
            
            tiempo_prom += calc_time(taxi)
            coste_prom += calc_cost(taxi)
            dist_prom += calc_dist(taxi)
            n_tray += 1
    tiempo_prom = round(tiempo_prom/n_tray, 2)
    
    end_time = delta_time(start_time, get_time())
    
    return end_time, (n_tray, tiempo_prom, coste_prom, dist_prom, peaje_prom, met_pago, propina_prom)

    
def calc_time(taxi):
    time_1 = str(taxi['pickup_datetime'])
    time_2 = str(taxi['dropoff_datetime'])
    year_1, month_1, day_1 = tuple(time_1.split(' ')[0].split("-"))
    year_1, month_1, day_1 = int(year_1), int(month_1), int(day_1)
    year_2, month_2, day_2 = tuple(time_2.split(' ')[0].split("-"))
    year_2, month_2, day_2 = int(year_2), int(month_2), int(day_2) 
    
    year_gap, month_gap, day_gap = year_2 - year_1, month_2 - month_1, day_2 - day_1
    minutes_1 = HHMMSS_to_minutes(time_1.split(' ')[1])
    minutes_2 = HHMMSS_to_minutes(time_2.split(' ')[1])
    
    if year_gap != 0 or month_gap != 0 or day_gap != 0:
        minutes_2 = year_gap * 525960 + month_gap * 43200 + day_gap * 1440
        
    return minutes_2 - minutes_1


def HHMMSS_to_minutes(time:str):
    hours, minutes, seconds = tuple(time.split(':'))
    hours, minutes, seconds = int(hours), int(minutes), int(seconds)
    return hours*60 + minutes + seconds/60


def calc_cost(taxi):
    total_amount = taxi['total_amount']
    return total_amount


def calc_dist(taxi):
    pass


def req_2(catalog):
    """
    Retorna el resultado del requerimiento 2
    """
    # TODO: Modificar el requerimiento 2
    pass


def req_3(catalog):
    """
    Retorna el resultado del requerimiento 3
    """
    # TODO: Modificar el requerimiento 3
    pass


def req_4(catalog):
    """
    Retorna el resultado del requerimiento 4
    """
    # TODO: Modificar el requerimiento 4
    pass


def req_5(catalog):
    """
    Retorna el resultado del requerimiento 5
    """
    # TODO: Modificar el requerimiento 5
    pass

def req_6(catalog):
    """
    Retorna el resultado del requerimiento 6
    """
    # TODO: Modificar el requerimiento 6
    pass


def req_7(catalog):
    """
    Retorna el resultado del requerimiento 7
    """
    # TODO: Modificar el requerimiento 7
    pass


def req_8(catalog):
    """
    Retorna el resultado del requerimiento 8
    """
    # TODO: Modificar el requerimiento 8
    pass


# Funciones para medir tiempos de ejecucion

def get_time():
    """
    devuelve el instante tiempo de procesamiento en milisegundos
    """
    return float(time.perf_counter()*1000)


def delta_time(start, end):
    """
    devuelve la diferencia entre tiempos de procesamiento muestreados
    """
    elapsed = float(end - start)
    return elapsed
