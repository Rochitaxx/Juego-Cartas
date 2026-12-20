"""La clase Batalla: el enfrentamiento completo entre dos equipos."""

import random

from .duelo import Duelo


class Batalla:
    """Batalla entre dos equipos de 5 cartas.

    La batalla se decide en duelos de 1 contra 1. En cada duelo el
    jugador elige su carta y el rival envía una al azar. Gana el
    equipo que elimina todas las cartas del contrario.
    """

    def __init__(self, equipo_jugador, equipo_rival):
        self.jugador = equipo_jugador   # Equipo del jugador
        self.rival = equipo_rival        # Equipo del rival

    def empezar(self):
        """Lucha la batalla completa y anuncia al ganador."""
        # Antes de empezar, todas las cartas se curan por completo.
        self.jugador.curar_todo()
        self.rival.curar_todo()

        print("\n" + "=" * 55)
        print(f"  BATALLA: {self.jugador.nombre} contra {self.rival.nombre}")
        print("=" * 55)

        numero_duelo = 1
        while not self.jugador.esta_derrotado() and not self.rival.esta_derrotado():
            self.jugador.mostrar()
            self.rival.mostrar()

            print(f"\n--- Duelo número {numero_duelo} ---")
            carta_jugador = self.carta_del_jugador()
            carta_rival = self.carta_del_rival()
            Duelo(carta_jugador, carta_rival).empezar()
            numero_duelo += 1

        self.anunciar_ganador()

    def carta_del_jugador(self):
        """Pide al jugador la carta que envía al siguiente duelo."""
        vivas = self.jugador.vivas()
        print("\nElige la carta que sale a combatir:")
        for numero, carta in enumerate(vivas, 1):
            print(f"   {numero}. {carta} -> {carta.vida}/{carta.vida_max} de vida, "
                  f"{carta.daño} de daño")
        while True:
            texto = input("Número de la carta: ").strip()
            if texto.isdigit() and 1 <= int(texto) <= len(vivas):
                return vivas[int(texto) - 1]
            print("Ese número no vale, prueba otra vez.")

    def carta_del_rival(self):
        """Elige al azar la carta que el rival envía al duelo."""
        return random.choice(self.rival.vivas())

    def anunciar_ganador(self):
        """Muestra por pantalla quién ha ganado la batalla."""
        print("\n" + "=" * 55)
        if not self.jugador.esta_derrotado():
            print(f"  ¡{self.jugador.nombre} HA GANADO LA BATALLA!")
        else:
            print(f"  {self.rival.nombre} TE HA DERROTADO... ¡Suerte la próxima!")
        print("=" * 55)
