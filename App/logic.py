import time
import os
import csv
import math as m

csv.field_size_limit(2147483647)

from DataStructures.List import array_list as lt
from DataStructures.Stack import stack as st
from DataStructures.Queue import queue as q

data_dir = os.path.dirname(os.path.realpath('__file__')) + '/Data/Challenge-1/'

def new_logic():
    """
    Crea el catalogo para almacenar las estructuras de datos
    """
    catalog = {
        "taxis": None,
        "neighborhoods": None
    }
    
    catalog['taxis'] = lt.new_list()
    catalog['neighborhoods'] = lt.new_list()
    return catalog


# Funciones para la carga de datos

def load_data(catalog, filename_taxi, filename_n):
    """
    Carga los datos del reto
    """
    return load_taxi(catalog, filename_taxi), load_neighborhoods(catalog, filename_n)

def load_taxi(catalog, filename):
    filename = data_dir + filename
    input_file = csv.DictReader(open(filename, encoding='utf-8'))
    i = 0
    for line in input_file:
        line['id'] = i
        lt.add_last(catalog['taxis'], line)
        i += 1
    return lt.size(catalog['taxis'])

def load_neighborhoods(catalog, filename):
    filename = data_dir + filename
    input_file = csv.DictReader(open(filename, encoding='utf-8'))
    for line in input_file:
        lt.add_last(catalog['neighborhoods'], line)
    return lt.size(catalog['neighborhoods'])

# Funciones de consulta sobre el catálogo

def get_data(catalog, id):
    """
    Retorna un dato por su ID.
    """
    taxis = catalog["taxis"]
    
    for i in range(taxis):
        taxi = lt.get_element(taxis, i)
        if taxi["id"] == id:
            return taxi
    return None


def req_1(catalog):
    """
    Retorna el resultado del requerimiento 1
    """
    # TODO: Modificar el requerimiento 1
    pass


def req_2(catalog):
    """
    Retorna el resultado del requerimiento 2
    """
    pass


def req_3(catalog, valor_min, valor_max):
    """
    Retorna el resultado del requerimiento 3
    """
    tiempo = get_time()
    
    total_trayectos = 0
    tiempo_promedio = 0
    precio_promedio = 0
    distancia_promedio = 0
    peajes_promedio = 0
    pasajeros = {}
    propina_promedio = 0
    fechas = {}
    taxis = catalog['taxis']
    for i in range(lt.size(taxis)):
        taxi = lt.get_element(taxis, i)
        pago = calc_cost(taxi)
        
        if pago >= float(valor_min) and pago <= float(valor_max):
            total_trayectos += 1
            tiempo_promedio += calc_time(taxi)
            precio_promedio += calc_cost(taxi)
            distancia_promedio += calc_dist(taxi)
            peajes_promedio += calc_peaje(taxi)
            p = taxi['passenger_count']
            if p not in pasajeros:
                pasajeros[p] = 1
            else:
                pasajeros[p] += 1
            propina_promedio += calc_tip(taxi)
            fecha = taxi['dropoff_datetime'].split(' ')[0]
            if fecha not in fechas:
                fechas[fecha] = 1
            else:
                fechas[fecha] += 1
    
    tiempo_promedio = round(tiempo_promedio / total_trayectos, 2)
    precio_promedio = round(precio_promedio / total_trayectos, 2)
    distancia_promedio = round(distancia_promedio / total_trayectos, 2)
    peajes_promedio = round(peajes_promedio / total_trayectos, 2)
    propina_promedio = round(propina_promedio / total_trayectos, 2)
    pasa = get_min_max(pasajeros, True)
    pasa = pasa + '-' + str(pasajeros[pasa])
    fecha = get_min_max(fechas, True)
    
    tiempo = delta_time(tiempo, get_time())
    
    return tiempo, total_trayectos, tiempo_promedio, precio_promedio, peajes_promedio, propina_promedio, pasa, fecha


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

# Funciones auxiliares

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
    total_amount = float(taxi['total_amount'])
    return total_amount

def calc_dist(taxi):
    
    lon_1 = m.radians(float(taxi['pickup_longitude']))
    lat_1 = m.radians(float(taxi['pickup_latitude']))
    lon_2 = m.radians(float(taxi['dropoff_longitude']))
    lat_2 = m.radians(float(taxi['dropoff_latitude']))
    
    return lat_distance(lon_1, lat_1, lon_2, lat_2)

def lat_distance(lon_1, lat_1, lon_2, lat_2):
    a = m.sin((lat_2 - lat_1)/2)**2 + m.cos(lat_1) * m.cos(lat_2) * m.sin((lon_2 - lon_1)/2)**2
    c = 2 * m.asin(m.sqrt(a))
    d = 3959 * c
    return d

def calc_peaje(taxi):
    
    peaje = float(taxi['tolls_amount'])
    return peaje

def add_method(taxi, methods):
    method = taxi['payment_type']
    if method not in methods:
        methods[method] = 1
    else:
        methods[method] += 1
    return methods

def calc_tip(taxi):
    tip = float(taxi['tip_amount'])
    return tip

def calc_pasajeros(taxi):
    return int(taxi['passenger_count'])

def get_neighborhood(catalog, taxi):
    
    neighborhoods = catalog['neighborhoods']
    lon_1 = m.radians(float(taxi['pickup_longitude']))
    lat_1 = m.radians(float(taxi['pickup_latitude']))
    lon_2 = m.radians(float(taxi['dropoff_longitude']))
    lat_2 = m.radians(float(taxi['dropoff_latitude']))
    nbh_p, d_p = None, 100000000000000 # neighborhood, distance from point to neighborhood "center"
    nbh_d, d_d = None, 100000000000000
    for i in range(lt.size(neighborhoods)):
        neighborhood = lt.get_element(neighborhoods, i)
        lon_n = m.radians(float(neighborhood['longitude']))
        lat_n = m.radians(float(neighborhood['latitude']))
        distance_p = lat_distance(lon_1, lat_1, lon_n, lat_n)
        distance_d = lat_distance(lon_2, lat_2, lon_n, lat_n)
        if nbh_p is None or d_p > distance_p:
            nbh_p, d_p = neighborhood, distance_p
        if nbh_d is None or d_d > distance_d:
            nbh_d, d_d = neighborhood, distance_d
    
    return nbh_p['neighborhood'], nbh_d['neighborhood']

def get_min_max(diccionario, mayor):
    n_min_max = max(diccionario.values()) if mayor else min(diccionario.values())
    index = list(diccionario.values()).index(n_min_max)
    neighs = list(diccionario.keys())
    neigh = neighs[index]
    return neigh

# Fin funciones aux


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
