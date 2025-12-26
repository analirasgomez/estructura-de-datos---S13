# Las colas de prioridad de implementas usando heaps 
import heapq

# Crear cola de prioridad 
cola_prioridad = []

# Insertar elementos con prioridad 
heapq.heappush(cola_prioridad,(2, "Estudiar 2h"))
heapq.heappush(cola_prioridad,(3, "Jugar al LOL"))
heapq.heappush(cola_prioridad,(1, "Enviar un mail"))

# Extraer elementos en orden de prioridad 
while cola_prioridad:
    prioridad, tarea = heapq.heappop(cola_prioridad)
    print(f"Tarea: {tarea}, Prioridad: {prioridad}")