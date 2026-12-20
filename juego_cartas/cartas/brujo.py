"""La carta Brujo (vida 100, daño 13)."""

from .carta_base import Carta


class Brujo(Carta):
    """El Brujo roba la vida de sus enemigos."""

    nombre = "Brujo"
    vida_base = 100
    daño_base = 13
    descripcion = "Robo de vida: se cura tanto daño como causa."

    def habilidad(self, enemigo, daño):
        curación = min(daño, self.vida_max - self.vida)
        self.vida += curación
        return daño, f"Robo de vida: recupera {curación} de vida ({self.vida}/{self.vida_max})"
