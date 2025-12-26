# Implementación de un Heap en Python

import heapq

# Crear un heap vacio
heap = []

# Insertar elementos 
heapq.heappush(heap, 10)
heapq.heappush(heap, 5)
heapq.heappush(heap, 20)

# Obetner elemento mínimo
min_element = heapq.heappop(heap)
print(min_element) # Salida: 5