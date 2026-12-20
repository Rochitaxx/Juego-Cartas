"""La carta Ninja (vida 100, daño 15)."""

from .carta_base import Carta


class Ninja(Carta):
    """El Ninja se funde en las sombras para no ser golpeado."""

    nombre = "Ninja"
    vida_base = 100
    daño_base = 15
    descripcion = "Evasión: esquiva por completo el próximo ataque que reciba."

    def habilidad(self, enemigo, daño):
        self.esquivar = True
        return daño, "Sombras: esquivará por completo el próximo ataque"
