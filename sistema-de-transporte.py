class Transporte:
    def mover(self):
        return "O transporte está se movendo..."

class Carro(Transporte):
    def mover(self):
        return "O carro está rodando a estada..."

class Bicicleta(Transporte):
    def mover(self):
        return "A bicicleta está pedalando..."

class Moto(Transporte):
    def mover(self):
        return "A moto está acelerando..."

Transportes=[Carro(), Bicicleta(), Moto()]
for transporte in Transportes:
    print(transporte.mover())
