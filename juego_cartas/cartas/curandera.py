"""La carta Curandera (vida 90, daño 11)."""

from .carta_base import Carta


class Curandera(Carta):
    """La Curandera se sana con luz sagrada."""

    nombre = "Curandera"
    vida_base = 90
    daño_base = 11
    descripcion = "Luz sanadora: recupera 25 de vida."

    def habilidad(self, enemigo, daño):
        curación = min(25, self.vida_max - self.vida)
        self.vida += curación
        return daño, f"Luz sanadora: recupera {curación} de vida ({self.vida}/{self.vida_max})"
