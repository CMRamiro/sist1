class Nodo:
    def __init__ (self,nombre):
        self.nombre = nombre
        self.conexiones = []
    def agregar_conexiones(self,nodo):
        self.conexiones.append(nodo)
    def enviar_mensajes(self,mesaje):
        print(f"\n{self.nombre} envía: {mensaje}")
        for nodo in self.conexiones:
            nodo.recibir_mensajes(mensajes,self.nombre)
    def recibir_mensajes(self,mensaje,remitente):
          print(f"{self.nombre} recibió de {remitente}: {mensaje}")