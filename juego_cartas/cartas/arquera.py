"""La carta Arquera (vida 95, daño 14)."""

from .carta_base import Carta


class Arquera(Carta):
    """La Arquera dispara dos flechas en vez de una."""

    nombre = "Arquera"
    vida_base = 95
    daño_base = 14
    descripcion = "Doble flecha: una flecha extra causa la mitad de daño."

    def habilidad(self, enemigo, daño):
        return daño + daño // 2, f"Doble flecha: {daño // 2} de daño extra"
