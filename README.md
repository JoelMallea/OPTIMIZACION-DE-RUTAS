# Sistema de Optimización de Rutas Deterministas y Metaheurísticas

## Arquitectura del Grafo
El sistema mantiene un grafo geográfico de las 25 capitales del Perú, operando de manera offline a través de la representación de coordenadas flotantes locales, las distancias matemáticas evaluadas según la Fórmula de Haversine y el motor cartográfico Plotly.

## Guía de Instalación y Ejecución
1. Instala las dependencias estipuladas asegurando usar un entorno virtual: 
   ```bash
   pip install -r requirements.txt
   ```
2. Ejecuta el archivo principal:
   ```bash
   python app.py
   ```
3. Accede al servidor de desarrollo (por defecto en http://127.0.0.1:8051).

## Paradigma Combinatorio y Análisis de Búsqueda: Búsqueda Exacta vs Metaheurística
La naturaleza del Problema del Agente Viajero (TSP), al requerir la búsqueda del circuito o ciclo hamiltoniano cerrado más eficiente conociendo todas las adyacencias y pesos, se cataloga formalmente dentro de la clase de problemas NP-hard en el ámbito de la Teoría de la Complejidad Computacional.

Dado el requerimiento de $n=25$ ciudades, el conjunto de posibles permutaciones de visita en un subgrafo completo se proyecta con la expresión factorial $\frac{(n-1)!}{2}$ para circuitos simétricos, resultando en un espacio de estado aproximado de $3.1 \times 10^{23}$ soluciones distintas. El uso de enfoques algorítmicos exactos y deterministas como Fuerza Bruta o ramificaciones elementales resultan ser completamente prohibitivos e impracticables para hardware moderno de uso general.

Frente a esta explosión combinatoria, proponemos un acercamiento metaheurístico a través de la aplicación de un Algoritmo Genético, un método de exploración basado en búsqueda estocástica inspirada en mecanismos biológicos poblacionales. Nuestra implementación incorpora una decodificación de rutas ordinal, la estrategia de selección competitiva de torneo, un operador de emparejamiento especializado por orden OX (Order Crossover) que preserva contigüidad posicional para permutaciones, y una perturbación por mutación de intercambio controlada. Esto justifica computacional y empíricamente un compromiso (trade-off) efectivo, logrando converger rápidamente hacia un óptimo local competitivo de alta calidad en un marco de tiempo polinomial idóneo para Sistemas Geográficos de Información Interactiva.
