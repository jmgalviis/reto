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

from datetime import datetime

def req_2(catalog, payment_type):
    """
    Retorna el resultado del requerimiento 2
    """
    # TODO: Modificar el requerimiento 2
    
    #guardo mi tiempo incial
    tiempo_inicial = get_time()
    
    #inicializamos variables
    num_trayectos = 0
    suma_duracion = 0
    suma_distancia = 0
    suma_costo = 0
    suma_peajes = 0
    suma_propinas = 0
    conteo_pasajeros = {}
    conteo_fechas = {}
    
     #comienzo ciclo con todos los valores de taxi
    for viaje in catalog['taxis']:
        
        if viaje['payment_type'] != payment_type: 
            continue
       
        num_trayectos += 1
         
        #aca entra el import datetime debido a que dropoff_datetime y pickup_datetime es un string, hay que sacar las horas, minutos y segundos
        inicio = datetime.strptime(viaje['pickup_datetime'], "%Y-%m-%d %H:%M:%S")
        fin = datetime.strptime(viaje['dropoff_datetime'], "%Y-%m-%d %H:%M:%S")
        resultado = fin - inicio
        minutos = (resultado).total_seconds() / 60
        suma_duracion += minutos
        
        #agregamos a la suma distancia 
        suma_distancia += viaje['trip_distance']
        
        #agregamos a la suma costo 
        suma_costo += viaje['total_amount']
            
        #agregamos a la suma peajos 
        suma_peajes += viaje['tolls_amount']
        
        #agregamos a la suma propinas 
        suma_propinas += viaje['tip_amount']
        
        #para esto colocamos una variable de viaje['passenger_count']
        p = viaje['passenger_count']
        if p in conteo_pasajeros:   #que pasa si esta
            conteo_pasajeros[p] += 1  
        else:
            conteo_pasajeros[p] = 1 #si no esta le colocamos uno
                
        fecha = viaje['dropoff_datetime']   
        anio = fecha[:10]   #aca cogemos los primeras 10 digitos
            
        if anio in conteo_fechas:
            conteo_fechas[anio] += 1  #que pasa si esta
        else:
            conteo_fechas[anio] = 1 #si no esta le colocamos uno
        
    #ahora calculamos los promedios dados en el requerimiento 2
    tiempo_promedio = suma_duracion / num_trayectos
    costo_promedio = suma_costo / num_trayectos
    distancia_promedio = suma_distancia / num_trayectos
    costo_peajes_promedio = suma_peajes / num_trayectos
    propinas_promedio = suma_propinas / num_trayectos
        
    # encontrar pasajero más frecuente
    pasajeros_mas_frecuente = max(conteo_pasajeros, key=conteo_pasajeros.get)
    cantidad_pasajeros = conteo_pasajeros[pasajeros_mas_frecuente]
    resultado_pasajeros = f"{pasajeros_mas_frecuente} -> {cantidad_pasajeros}"

    # encontramos fecha más frecuente
    fecha_mas_frecuente = max(conteo_fechas, key=conteo_fechas.get)
    cantidad_fechas = conteo_fechas[fecha_mas_frecuente]
    resultado_fecha = f"{fecha_mas_frecuente} -> {cantidad_fechas}"
    
    # medimos tiempo final
    tiempo_final = get_time()
    tiempo_ejecucion = delta_time(tiempo_inicial, tiempo_final)

    # retornamos  resultados en un solo paquete, es dceir un dict
    return {
        "tiempo_ejecucion": tiempo_ejecucion,
        "num_trayectos": num_trayectos,
        "tiempo_promedio": tiempo_promedio,
        "costo_promedio": costo_promedio,
        "distancia_promedio": distancia_promedio,
        "costo_peajes_promedio": costo_peajes_promedio,
        "propinas_promedio": propinas_promedio,
        "pasajeros_mas_frecuente": resultado_pasajeros,
        "fecha_final_mas_frecuente": resultado_fecha
    }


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
