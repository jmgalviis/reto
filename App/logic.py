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
    input_file = csv.DictReader(open(filename, encoding='utf-8'), delimiter= ';')
    for line in input_file:
        line['latitude'] = line['latitude'].replace(',', '.')
        line['longitude'] = line['longitude'].replace(',', '.')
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


def req_1(catalog, qt_pasajeros:str):
    """
    Retorna el resultado del requerimiento 1
    """
    start_time = get_time()
    
    taxis = catalog['taxis']
    # inicializar variables
    n_tray = 0; tiempo_prom = 0; coste_prom = 0; dist_prom = 0; peaje_prom = 0; metodos_de_pago = {}; propina_prom = 0
    for i in range(lt.size(taxis)):
        taxi = lt.get_element(taxis, i)
        if taxi['passenger_count'] == qt_pasajeros:
            
            tiempo_prom += calc_time(taxi)
            coste_prom += calc_cost(taxi)
            dist_prom += calc_dist(taxi)
            peaje_prom += calc_peaje(taxi)
            propina_prom += calc_tip(taxi)
            metodos_de_pago = add_method(taxi, metodos_de_pago)
            n_tray += 1
    tiempo_prom = round(tiempo_prom/n_tray, 2)
    coste_prom = round(coste_prom/n_tray, 2)
    dist_prom = round(dist_prom/n_tray, 2)
    peaje_prom = round(peaje_prom/n_tray, 2)
    propina_prom = round(propina_prom/n_tray, 2)
    
    met_pago = f"{max(metodos_de_pago)} - {str(metodos_de_pago[max(metodos_de_pago)])}"
    
    end_time = delta_time(start_time, get_time())
    
    return end_time, (n_tray, tiempo_prom, coste_prom, dist_prom, peaje_prom, met_pago, propina_prom)

# aux req_1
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
# fin aux req_1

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


def req_4(catalog, filtro_costo:str, fecha_inicial:str, fecha_final:str):
    """
    Retorna el resultado del requerimiento 4
    """
    start_time = get_time()
    
    taxis = catalog['taxis']
    neighborhoods = catalog['neighborhoods']
    n_tray = {}
    n_neigh = {}
    n_distance = {}
    n_time = {}
    n_cost = {}
    filtro_costo = 'MAYOR' if filtro_costo.lower().strip() == 'MAYOR'.lower() else 'MENOR'
    mayor = True if filtro_costo == 'MAYOR' else False
    filtro_costo = 'MAYOR' if filtro_costo == 'MAYOR' else 'MENOR'
    
    for i in range(lt.size(taxis)):
        taxi = lt.get_element(taxis, i)
        date = str(taxi['pickup_datetime']).split(" ")[0]
        if date >= fecha_inicial and date <= fecha_final:
            nbh_pair = get_neighborhood(neighborhoods, taxi)
            
            if nbh_pair not in n_neigh:
                n_neigh[nbh_pair] = calc_cost(taxi)
                n_distance[nbh_pair] = calc_dist(taxi)
                n_time[nbh_pair] = calc_time(taxi)
                n_cost[nbh_pair] = calc_cost(taxi)
                n_tray[nbh_pair] = 1
            else:
                n_neigh[nbh_pair] += calc_cost(taxi)
                n_distance[nbh_pair] += calc_dist(taxi)
                n_time[nbh_pair] += calc_time(taxi)
                n_cost[nbh_pair] += calc_cost(taxi)
                n_tray[nbh_pair] += 1
    
    for key, value in n_neigh.items():
        n_neigh[key] = value / n_tray[key]
        
    n_min_max = max(n_neigh.values()) if mayor else min(n_neigh.values())
    index = list(n_neigh.values()).index(n_min_max)
    neighs = list(n_neigh.keys())
    neigh = neighs[index]
    
    distance = round(n_distance[neigh]/n_tray[neigh], 2)
    time = round(n_time[neigh]/n_tray[neigh], 2)
    cost = round(n_cost[neigh]/n_tray[neigh], 2)
    tray = round(n_tray[neigh]/n_tray[neigh], 2)
        
    end_time = delta_time(start_time, get_time())
    
    return end_time, filtro_costo, sum(list(n_tray.values())), (neigh[0], neigh[1], distance, time, cost, tray)


def get_neighborhood(neighborhoods, taxi):
    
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
