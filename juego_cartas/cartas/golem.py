"""La carta Golem (vida 160, daño 14)."""

from .carta_base import Carta


class Golem(Carta):
    """El Golem se enfurece y golpea cada vez más fuerte."""

    nombre = "Golem"
    vida_base = 160
    daño_base = 14
    descripcion = "Furia de piedra: gana 4 de daño permanente."

    def habilidad(self, enemigo, daño):
        self.daño += 4
        return daño, f"Furia de piedra: su daño sube a {self.daño}"
