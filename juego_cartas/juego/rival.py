"""La clase Rival: un adversario aleatorio con 5 cartas al azar."""

import random

from cartas import TODAS_LAS_CARTAS
from .equipo import Equipo


class Rival(Equipo):
    """El rival del jugador: se crea solo, con nombre y cartas al azar.

    Hereda de Equipo, así que puede hacer todo lo que hace un equipo
    (mostrarse, curarse...), pero nadie elige sus cartas: salen al azar.
    """

    # Nombres posibles para el rival
    NOMBRES = ["Morgana", "Kael", "Ulric", "Selene", "Draven", "Yuki"]

    def __init__(self):
        nombre = random.choice(self.NOMBRES)
        cartas = [clase() for clase in random.sample(TODAS_LAS_CARTAS, 5)]
        super().__init__(nombre, cartas)
