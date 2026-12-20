"""Paquete con la lógica del juego.

- equipo.py: la clase Equipo (elegir y gestionar las 5 cartas).
- rival.py: la clase Rival (adversario aleatorio).
- duelo.py: la clase Duelo (combate de 1 carta contra 1 carta).
- batalla.py: la clase Batalla (dos equipos frente a frente).
- menu.py: la clase Menu (arranque y menús del juego).
"""

from .equipo import Equipo
from .rival import Rival
from .duelo import Duelo
from .batalla import Batalla
from .menu import Menu
