"""La carta Mago (vida 80, daño 17)."""

from .carta_base import Carta


class Mago(Carta):
    """El Mago congela a su enemigo."""

    nombre = "Mago"
    vida_base = 80
    daño_base = 17
    descripcion = "Congelación: el enemigo pierde su próximo turno."

    def habilidad(self, enemigo, daño):
        enemigo.aturdido = True
        return daño, f"Congelación: {enemigo.nombre} perderá su próximo turno"
