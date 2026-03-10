class Ticket:
    contador = 0

    def __init__(self, usuario, problema):
        Ticket.contador += 1
        self.id = Ticket.contador
        self.usuario = usuario
        self.problema = problema
        self.estado = "abierto"
        self.ob = []

    def cerrar(self):
        self.estado = "cerrado"

    def mostrar_info(self):
        print("ID: ", self.id)
        print("Usuario: ", self.usuario)
        print("Problema: ", self.problema)
        print("Estado: ", self.estado)
