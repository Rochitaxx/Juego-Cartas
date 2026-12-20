"""Paquete de las 10 cartas del juego.

Cada carta tiene su propio archivo y su propia clase. Aquí se
importan todas y se reúnen en la lista TODAS_LAS_CARTAS, que es lo
que usa el programa principal.
"""

from .carta_base import Carta
from .dragon import Dragon
from .caballero import Caballero
from .curandera import Curandera
from .asesino import Asesino
from .brujo import Brujo
from .golem import Golem
from .arquera import Arquera
from .vampiro import Vampiro
from .ninja import Ninja
from .mago import Mago

# Las 10 cartas del juego (aquí guardamos las clases, todavía sin crear).
TODAS_LAS_CARTAS = [
    Dragon, Caballero, Curandera, Asesino, Brujo,
    Golem, Arquera, Vampiro, Ninja, Mago,
]
