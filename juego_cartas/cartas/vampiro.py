"""La carta Vampiro (vida 110, daño 12)."""

from .carta_base import Carta


class Vampiro(Carta):
    """El Vampiro hipnotiza y debilita a su enemigo."""

    nombre = "Vampiro"
    vida_base = 110
    daño_base = 12
    descripcion = "Hipnosis: reduce en 3 el daño del enemigo (nunca por debajo de 1)."

    def habilidad(self, enemigo, daño):
        enemigo.daño = max(1, enemigo.daño - 3)
        return daño, f"Hipnosis: el daño de {enemigo.nombre} baja a {enemigo.daño}"
