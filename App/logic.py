import time
import os
import csv
import math as m

csv.field_size_limit(2147483647)

from DataStructures.List import array_list as lt
from DataStructures.Stack import stack as st
from DataStructures.Queue import queue as q

data_dir = os.path.dirname(os.path.realpath('__file__')) + '/Data/Challenge-1/'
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

from datetime import datetime

def req_2(catalog, payment_type):
    """
    Retorna el resultado del requerimiento 2
    """    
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


def req_4(catalog, filtro_costo:str, fecha_inicial:str, fecha_final:str):
    """
    Retorna el resultado del requerimiento 4
    """
    start_time = get_time()
    
    taxis = catalog['taxis']
    n_tray = {}
    n_neigh = {}
    n_distance = {}
    n_time = {}
    n_cost = {}
    total_filtro = 0
    filtro_costo = 'MAYOR' if filtro_costo.lower().strip() == 'MAYOR'.lower() else 'MENOR'
    mayor = True if filtro_costo == 'MAYOR' else False
    
    for i in range(lt.size(taxis)):
        taxi = lt.get_element(taxis, i)
        date = str(taxi['pickup_datetime']).split(" ")[0]
        if date >= fecha_inicial and date <= fecha_final:
            nbh_pair = get_neighborhood(catalog, taxi)
            total_filtro += 1
            
            if nbh_pair not in n_neigh: # posible cambio por nbh_pair[0] or nbh_pair[1], tal que no importe el orden de la pareja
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
        
    neigh = get_min_max(n_neigh, mayor)
    
    tray = n_tray[neigh]
    distance = round(n_distance[neigh]/tray, 2)
    time = round(n_time[neigh]/tray, 2)
    cost = round(n_cost[neigh]/tray, 2)
    
    info = neigh[0], neigh[1], distance, time, cost, tray

    end_time = delta_time(start_time, get_time())
    
    return end_time, filtro_costo, total_filtro, info


def req_5(catalog, filtro_costo:str, fecha_inicial:str, fecha_final:str):
    """
    Retorna el resultado del requerimiento 5
    """
    start_time = get_time()
    
    taxis = catalog['taxis']
    time_slot_cost = {}
    time_slot_n = {}
    time_slot_distance = {}
    time_slot_time = {}
    time_slot_pasajeros = {}
    max_cost = {}
    min_cost = {}
    total_filtro = 0
    filtro_costo = 'MAYOR' if filtro_costo.lower().strip() == 'MAYOR'.lower() else 'MENOR'
    mayor = True if filtro_costo == 'MAYOR' else False
    
    for i in range(lt.size(taxis)):
        taxi = lt.get_element(taxis, i)
        date, time = str(taxi['pickup_datetime']).split(" ")[0], str(taxi['pickup_datetime']).split(" ")[1]
        total_filtro += 1
        
        if date >= fecha_inicial and date <= fecha_final:
            slot = time.split(":")[0]
            p = calc_cost(taxi)
            if slot not in time_slot_cost:
                time_slot_cost[slot] = calc_cost(taxi)
                time_slot_distance[slot] = calc_dist(taxi)
                time_slot_time[slot] = calc_time(taxi)
                time_slot_pasajeros[slot] = calc_pasajeros(taxi)
                max_cost[slot] = p
                min_cost[slot] = p
                time_slot_n[slot] = 1
            else:
                time_slot_cost[slot] += calc_cost(taxi)
                time_slot_distance[slot] += calc_dist(taxi)
                time_slot_time[slot] += calc_time(taxi)
                time_slot_pasajeros[slot] += calc_pasajeros(taxi)
                max_cost[slot] = p if p > max_cost[slot] else max_cost[slot]
                min_cost[slot] = p if p < min_cost[slot] else min_cost[slot]
                time_slot_n[slot] += 1
    
    for key, value in time_slot_cost.items():
        time_slot_cost[key] = value / time_slot_n[key]
    
    t = get_min_max(time_slot_cost, mayor)
    
    n = time_slot_n[t]
    distance = round(time_slot_distance[t] / n, 2)
    time_ = round(time_slot_time[t] / n, 2)
    pasajeros = round(time_slot_pasajeros[t] / n)
    
    str_ts = f'[{int(t)}, {int(t)+1 if t != 23 else 0})'
    info = str_ts, n, distance, time_, pasajeros, (max_cost[t], min_cost[t])
    
    end_time = delta_time(start_time, get_time())
    
    return end_time, filtro_costo, total_filtro, info


def req_6(catalog, barrio:str, fecha_inicial:str, fecha_final:str):
    """
    Retorna el resultado del requerimiento 6
    """
    start_time = get_time()
    
    taxis = catalog['taxis']
    total_filtro = 0
    distancia = 0
    tiempo = 0
    n = 0
    barrio_veces = {}
    m_pago = {}
    m_pago_precio = {}
    m_pago_tiempo = {}
    
    for i in range(lt.size(taxis)):
        taxi = lt.get_element(taxis, i)
        date = str(taxi['pickup_datetime']).split(" ")[0]
        
        if date >= fecha_inicial and date <= fecha_final:
            pickup, dropoff = get_neighborhood(catalog, taxi)
            total_filtro += 1
            
            if pickup == barrio:
                method = taxi['payment_type']
                distancia += calc_dist(taxi)
                tiempo += calc_time(taxi)
                n += 1
                if dropoff not in barrio_veces:
                    barrio_veces[dropoff] = 1
                else:
                    barrio_veces[dropoff] += 1
                
                if method not in m_pago:
                    m_pago[method] = 1
                    m_pago_precio[method] = calc_dist(taxi)
                    m_pago_tiempo[method] = calc_time(taxi)
                else:
                    m_pago[method] += 1
                    m_pago_precio[method] += calc_dist(taxi)
                    m_pago_tiempo[method] += calc_time(taxi)
                    
    for key in m_pago.keys():
        i = m_pago[key]
        m_pago_precio[key] = round(m_pago_precio[key] / i, 2)
        m_pago_tiempo[key] = round(m_pago_tiempo[key] / i, 2)
        
    distancia = round(distancia/n, 2)
    tiempo = round(tiempo/n, 2)
    m_pago_mas_pago = get_min_max(m_pago_precio, True)
    barrio_mas = get_min_max(barrio_veces, True)
    m_pago_mas_usado = get_min_max(m_pago, True)
    m_pago_return = {}
    
    for key in m_pago.keys():
        m_pago_return[key] = (
            m_pago[key],
            m_pago_precio[key],
            True if key == m_pago_mas_usado else False,
            True if key == m_pago_mas_pago else False,
            m_pago_tiempo[key],
        )
    
    end_time = delta_time(start_time, get_time())
    
    return end_time, total_filtro, distancia, tiempo, barrio_mas, m_pago_return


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
