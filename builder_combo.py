class ComboFastFood:
    def __init__(self):
        self.hamburguesa = None
        self.bebida = None
        self.papas = None

    def mostrar_combo(self):
        print("Combo de fast food")
        print("Hamburguesa:", self.hamburguesa)
        print("Bebida:", self.bebida)
        print("Papas fritas:", self.papas)


class ComboBuilder:
    def __init__(self):
        self.combo = ComboFastFood()

    def agregar_hamburguesa(self, hamburguesa):
        self.combo.hamburguesa = hamburguesa
        return self

    def agregar_bebida(self, bebida):
        self.combo.bebida = bebida
        return self

    def agregar_papas(self, papas):
        self.combo.papas = papas
        return self

    def construir(self):
        return self.combo


combo1 = ComboBuilder().agregar_hamburguesa("Hamburguesa doble").agregar_bebida("Gaseosa").agregar_papas("Papas grandes").construir()

combo1.mostrar_combo()
