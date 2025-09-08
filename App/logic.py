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
