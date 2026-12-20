"""
LA BATALLA DE LAS 10 CARTAS
===========================

Juego de cartas por turnos para jugar en la consola.

Organización del código:

- cartas/carta_base.py: la clase Carta, base de todas las cartas,
  y los ajustes comunes (nivel máximo, subidas por nivel...).
- cartas/dragon.py, cartas/caballero.py, ...: cada carta tiene su
  propio archivo y su propia clase, con su vida, su daño y su
  habilidad especial.
- juego/equipo.py: la clase Equipo, para elegir y gestionar las
  5 cartas de un jugador (a mano o al azar).
- juego/rival.py: la clase Rival, que crea al adversario aleatorio.
- juego/duelo.py: la clase Duelo, el combate de 1 carta contra 1.
- juego/batalla.py: la clase Batalla, el enfrentamiento completo.
- juego/menu.py: la clase Menu, que arranca el juego y sus menús.
- Este archivo (juego_cartas.py) solo arranca el juego.

Cómo se juega:

- Formas un equipo de 5 cartas: eligiéndolas una a una o al azar.
- Te enfrentas a un rival aleatorio con otras 5 cartas.
- La batalla son duelos de 1 contra 1: en cada duelo eliges la carta
  que sale a combatir.
- Al atacar hay un 30% de probabilidad de activar la habilidad.
- Cada carta que gana un duelo sube 1 nivel (más vida y más daño),
  hasta llegar al nivel 10.

Para ejecutarlo:  python juego_cartas.py
"""

from juego.menu import Menu

# Esto hace que el juego solo arranque si ejecutas este archivo
# directamente (python juego_cartas.py), no si lo importas desde otro.
if __name__ == "__main__":
    Menu().arrancar()
