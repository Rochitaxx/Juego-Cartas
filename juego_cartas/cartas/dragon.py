"""La carta Dragón (vida 120, daño 18)."""

from .carta_base import Carta


class Dragon(Carta):
    """El Dragón quema al enemigo con su aliento de fuego."""

    nombre = "Dragón"
    vida_base = 120
    daño_base = 18
    descripcion = "Aliento de fuego: el ataque causa el doble de daño."

    def habilidad(self, enemigo, daño):
        return daño * 2, "Aliento de fuego: ¡el daño se duplica!"
