import random
from logic.haversine import calcular_distancia

def ejecutar_algoritmo_genetico(lista_ciudades, coordenadas, generaciones=200, tam_poblacion=100, tasa_mutacion=0.05):
    
    def crear_individuo():
        individuo = list(lista_ciudades)
        random.shuffle(individuo)
        return individuo

    def calcular_fitness(cronologia_ruta):
        distancia_total = 0.0
        n = len(cronologia_ruta)
        for i in range(n):
            origen = cronologia_ruta[i]
            destino = cronologia_ruta[(i + 1) % n]
            lat1, lon1 = coordenadas[origen]
            lat2, lon2 = coordenadas[destino]
            distancia_total += calcular_distancia(lat1, lon1, lat2, lon2)
        return (1.0 / distancia_total if distancia_total > 0 else 0), distancia_total

    def seleccion_torneo(poblacion, k=3):
        seleccionados = random.sample(poblacion, k)
        seleccionados.sort(key=lambda ind: calcular_fitness(ind)[0], reverse=True)
        return seleccionados[0]

    def cruce_ordenado_ox(padre1, padre2):
        n = len(padre1)
        inicio, fin = sorted(random.sample(range(n), 2))
        hijo = [None] * n
        hijo[inicio:fin] = padre1[inicio:fin]
        
        pos = fin
        for ciudad in padre2:
            if ciudad not in hijo:
                if pos >= n:
                    pos = 0
                hijo[pos] = ciudad
                pos += 1
        return hijo

    def mutacion_intercambio(individuo):
        if random.random() < tasa_mutacion:
            i, j = random.sample(range(len(individuo)), 2)
            individuo[i], individuo[j] = individuo[j], individuo[i]
        return individuo

    poblacion = [crear_individuo() for _ in range(tam_poblacion)]
    
    mejor_ruta_global = None
    mejor_distancia_global = float('inf')
    historial_distancias = []

    for gen in range(generaciones):
        nueva_poblacion = []
        
        poblacion.sort(key=lambda ind: calcular_fitness(ind)[0], reverse=True)
        mejor_individuo_gen = poblacion[0]
        _, dist_gen = calcular_fitness(mejor_individuo_gen)
        
        if dist_gen < mejor_distancia_global:
            mejor_distancia_global = dist_gen
            mejor_ruta_global = list(mejor_individuo_gen)
            
        historial_distancias.append(mejor_distancia_global)
        
        nueva_poblacion.append(poblacion[0])
        nueva_poblacion.append(poblacion[1])
        
        while len(nueva_poblacion) < tam_poblacion:
            padre1 = seleccion_torneo(poblacion)
            padre2 = seleccion_torneo(poblacion)
            hijo = cruce_ordenado_ox(padre1, padre2)
            hijo = mutacion_intercambio(hijo)
            nueva_poblacion.append(hijo)
            
        poblacion = nueva_poblacion
        
    return mejor_ruta_global, historial_distancias
