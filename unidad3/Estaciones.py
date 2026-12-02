class Estacion:
    def __init__(self, nombre):
        self.nombre = nombre
        self.sig = None #Estación siguiente
        self.ant = None #Estación anterior

class LineaMetro:
    def __init__(self):
        self.cabeza = None
        self.actual = None #Posicion actual del tren

    def agregar_estacion(self, nombre):
        nueva = Estacion(nombre)
        if not self.cabeza:
            self.cabeza = nueva
            self.actual = nueva
            print(f"🚆 Tren iniciado en la terminal: {self.actual.nombre}")
            return
            
        #Recorrer hasta la ultima estación
        temp = self.cabeza
        while temp.sig:
            temp = temp.sig

        #Conexion en ambas direcciones
        temp.sig = nueva
        nueva.ant = temp 
        print(f"📍 Estación agregada: {nombre}")



    def avanzar(self):
        if self.actual and self.actual.sig:
            self.actual = self.actual.sig
            print(f"➡️ Avanzando a: {self.actual.nombre}")
        else:
            print("🔴 Llegaste a la estación final de la línea")

    def retroceder(self):
        if self.actual and self.actual.ant:
            self.actual = self.actual.ant
            print(f"⬅️ Retrocediendo a: {self.actual.nombre}")
        else:
            print("🔴Estas en la primera estación de la línea")

# Uso del metro
metro = LineaMetro()

#Crear la línea de metro
metro.agregar_estacion("Estación Central")    
metro.agregar_estacion("Estación Universidad")
metro.agregar_estacion("Estación Aeropuerto")

#Mover el tren
metro.avanzar() #Avanza a: Estacion universidad
metro.avanzar() #Avanza a: Estacion aeropuerto
metro.avanzar() #Avisa que llego a la estacion final

metro.retroceder()