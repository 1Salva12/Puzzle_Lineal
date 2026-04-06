# buscador/arbol.py
class Nodo:
    def __init__(self, datos, padre=None):
        self.datos = datos
        self.padre = padre
        self.hijos = []

    def get_datos(self):
        return self.datos

    def get_padre(self):
        return self.padre

    def set_hijos(self, hijos):
        self.hijos = hijos
        for h in self.hijos:
            h.padre = self

    def en_lista(self, lista_nodos):
        for n in lista_nodos:
            if self.datos == n.get_datos():
                return True
        return False