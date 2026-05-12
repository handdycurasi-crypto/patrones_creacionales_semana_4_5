class Transporte:
    def entregar(self):
        pass


class Camion(Transporte):
    def entregar(self):
        return "Entrega por carretera usando camion"


class Barco(Transporte):
    def entregar(self):
        return "Entrega por mar usando barco"


class Avion(Transporte):
    def entregar(self):
        return "Entrega por aire usando avion"


class FactoryTransporte:
    @staticmethod
    def crear_transporte(tipo):
        if tipo == "camion":
            return Camion()
        elif tipo == "barco":
            return Barco()
        elif tipo == "avion":
            return Avion()
        else:
            return None


transporte1 = FactoryTransporte.crear_transporte("camion")
transporte2 = FactoryTransporte.crear_transporte("barco")
transporte3 = FactoryTransporte.crear_transporte("avion")

print(transporte1.entregar())
print(transporte2.entregar())
print(transporte3.entregar())
