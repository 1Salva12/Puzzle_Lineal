# buscador/views.py
from django.shortcuts import render
from .arbol import Nodo

def buscar_solucion_DFS(estado_inicial, solucion):
    solucionado = False
    nodos_visitados = []
    nodos_frontera = []
    nodo_inicial = Nodo(estado_inicial)
    nodos_frontera.append(nodo_inicial)
    
    while (not solucionado) and len(nodos_frontera) != 0:
        nodo = nodos_frontera.pop()
        nodos_visitados.append(nodo)
        
        if nodo.get_datos() == solucion:
            solucionado = True
            return nodo
        else:
            dato_nodo = nodo.get_datos()
            # Definición de hijos según tus reglas
            hijo_izq = [dato_nodo[1], dato_nodo[0], dato_nodo[2], dato_nodo[3]]
            hijo_cen = [dato_nodo[0], dato_nodo[2], dato_nodo[1], dato_nodo[3]]
            hijo_der = [dato_nodo[0], dato_nodo[1], dato_nodo[3], dato_nodo[2]]
            
            nuevos_hijos = []
            for h_datos in [hijo_izq, hijo_cen, hijo_der]:
                h_nodo = Nodo(h_datos)
                if not h_nodo.en_lista(nodos_visitados) and not h_nodo.en_lista(nodos_frontera):
                    nuevos_hijos.append(h_nodo)
                    nodos_frontera.append(h_nodo)
            
            nodo.set_hijos(nuevos_hijos)
    return None

def index(request):
    resultado = None
    error = None
    
    if request.method == "POST":
        try:
            # Convertir la entrada de texto "4, 2, 3, 1" en lista [4, 2, 3, 1]
            entrada_raw = request.POST.get("estado_inicial")
            estado_inicial = [int(x.strip()) for x in entrada_raw.split(",")]
            solucion = [1, 2, 3, 4] # Objetivo fijo o puedes hacerlo dinámico
            
            nodo_solucion = buscar_solucion_DFS(estado_inicial, solucion)
            
            if nodo_solucion:
                resultado = []
                nodo = nodo_solucion
                while nodo is not None:
                    resultado.append(nodo.get_datos())
                    nodo = nodo.get_padre()
                resultado.reverse()
            else:
                error = "No se encontró solución."
        except Exception as e:
            error = f"Error en los datos: {e}. Asegúrate de usar el formato: 4, 2, 3, 1"

    return render(request, 'buscador/index.html', {'resultado': resultado, 'error': error})