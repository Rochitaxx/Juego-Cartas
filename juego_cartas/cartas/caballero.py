"""La carta Caballero (vida 150, daño 13)."""

from .carta_base import Carta


class Caballero(Carta):
    """El Caballero se protege con su escudo mientras ataca."""

    nombre = "Caballero"
    vida_base = 150
    daño_base = 13
    descripcion = "Escudo: el próximo daño que reciba se reduce a la mitad."

    def habilidad(self, enemigo, daño):
        self.escudo = True
        return daño, "Escudo en alto: el próximo daño recibido se reduce a la mitad."
