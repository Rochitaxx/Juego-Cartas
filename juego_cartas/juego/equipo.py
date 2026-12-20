"""La clase Equipo: un conjunto de 5 cartas y cómo se elige."""

import random

from cartas import TODAS_LAS_CARTAS


def listar_cartas_disponibles(clases):
    """Muestra las cartas que se pueden elegir, con sus datos."""
    print("\nCartas disponibles:")
    for numero, clase in enumerate(clases, 1):
        print(f"   {numero}. {clase.nombre}: {clase.vida_base} de vida, "
              f"{clase.daño_base} de daño")
        print(f"      Habilidad: {clase.descripcion}")


class Equipo:
    """Un equipo de 5 cartas controlado por alguien.

    Sabe formarse (a mano o al azar), mostrarse por pantalla y
    consultar qué cartas siguen vivas.
    """

    def __init__(self, nombre, cartas):
        self.nombre = nombre   # Quién controla el equipo
        self.cartas = cartas   # Lista con sus 5 cartas

    # -----------------------------------------------------------------
    # Formas de crear un equipo. Se usan así:
    #     Equipo.elegir("Ana"), Equipo.a_mano("Ana"), Equipo.al_azar("Ana")
    # -----------------------------------------------------------------

    @classmethod
    def elegir(cls, nombre):
        """Pregunta cómo formar el equipo y lo crea."""
        print("\n¿Cómo quieres formar tu equipo de 5 cartas?")
        print("   1. Elegirlas yo mismo, una por una")
        print("   2. Que el juego las elija al azar")
        while True:
            opcion = input("Elige una opción (1 o 2): ").strip()
            if opcion == "1":
                return cls.a_mano(nombre)
            if opcion == "2":
                return cls.al_azar(nombre)
            print("Ese número no vale, prueba otra vez.")

    @classmethod
    def a_mano(cls, nombre):
        """Crea un equipo con las 5 cartas que elija el jugador."""
        cartas = []
        while len(cartas) < 5:
            print(f"\nTe quedan {5 - len(cartas)} cartas por elegir.")
            # Todas las cartas que aún no han sido elegidas:
            elegidas = [type(carta) for carta in cartas]
            disponibles = [clase for clase in TODAS_LAS_CARTAS
                           if clase not in elegidas]
            listar_cartas_disponibles(disponibles)
            texto = input(f"Elige una carta (1-{len(disponibles)}): ").strip()
            if texto.isdigit() and 1 <= int(texto) <= len(disponibles):
                cartas.append(disponibles[int(texto) - 1]())
            else:
                print("Ese número no vale, prueba otra vez.")
        equipo = cls(nombre, cartas)
        equipo.mostrar("Tu equipo queda así")
        return equipo

    @classmethod
    def al_azar(cls, nombre):
        """Crea un equipo con 5 cartas elegidas al azar."""
        cartas = [clase() for clase in random.sample(TODAS_LAS_CARTAS, 5)]
        equipo = cls(nombre, cartas)
        equipo.mostrar("El azar ha elegido estas cartas para ti")
        return equipo

    # -----------------------------------------------------------------
    # Consultas y acciones sobre el equipo
    # -----------------------------------------------------------------

    def vivas(self):
        """Devuelve la lista de cartas del equipo que siguen vivas."""
        return [carta for carta in self.cartas if carta.esta_viva()]

    def esta_derrotado(self):
        """Devuelve True si al equipo no le queda ninguna carta viva."""
        return not self.vivas()

    def curar_todo(self):
        """Restaura la vida de todas las cartas al máximo."""
        for carta in self.cartas:
            carta.vida = carta.vida_max

    def mostrar(self, titulo=None):
        """Muestra el estado del equipo por pantalla."""
        if titulo is None:
            titulo = f"Cartas de {self.nombre}"
        print(f"\n{titulo}:")
        for numero, carta in enumerate(self.cartas, 1):
            if carta.esta_viva():
                estado = f"{carta.vida}/{carta.vida_max} de vida, {carta.daño} de daño"
            else:
                estado = "DERROTADA"
            print(f"   {numero}. {carta} -> {estado}")
