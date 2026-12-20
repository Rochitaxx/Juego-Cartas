"""La carta Asesino (vida 85, daño 15)."""

from .carta_base import Carta, DAÑO_VENENO


class Asesino(Carta):
    """El Asesino envenena a su víctima."""

    nombre = "Asesino"
    vida_base = 85
    daño_base = 15
    descripcion = f"Veneno: el enemigo sufre {DAÑO_VENENO} de daño extra durante 3 turnos."

    def habilidad(self, enemigo, daño):
        enemigo.veneno = 3
        return daño, f"Veneno: {enemigo.nombre} sufrirá {DAÑO_VENENO} de daño durante 3 turnos"
