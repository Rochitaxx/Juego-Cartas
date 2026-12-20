"""La clase Menu: arranca el juego y controla sus menús."""

from .equipo import Equipo
from .rival import Rival
from .batalla import Batalla


class Menu:
    """Menús del juego.

    Saluda al jugador, deja formar el equipo, lanza batallas contra
    rivales aleatorios y ofrece las opciones de después de cada batalla.
    """

    def arrancar(self):
        """Arranca el juego: saludo, equipo y batallas hasta que salgas."""
        print("=" * 55)
        print("     LA BATALLA DE LAS 10 CARTAS")
        print("=" * 55)
        print("Forma un equipo de 5 cartas, gana duelos para subir de")
        print("nivel (hasta el nivel 10) y derrota a tus rivales.")

        nombre = input("\n¿Cómo te llamas? ").strip() or "Jugador"
        equipo = Equipo.elegir(nombre)

        while True:
            # Cada partida: un rival nuevo con 5 cartas nuevas (nivel 1).
            rival = Rival()
            print(f"\nTu rival será {rival.nombre}.")
            rival.mostrar()

            Batalla(equipo, rival).empezar()

            opcion = self.menu_tras_batalla()
            if opcion == "2":
                # Equipo nuevo: las cartas vuelven a nivel 1.
                equipo = Equipo.elegir(nombre)
            elif opcion == "3":
                print("\n¡Gracias por jugar! Adiós.")
                break

    def menu_tras_batalla(self):
        """Menú que aparece al terminar una batalla. Devuelve la opción."""
        print("\n¿Qué quieres hacer ahora?")
        print("   1. Otra batalla con las mismas cartas (conservan su nivel)")
        print("   2. Formar un equipo nuevo (las cartas vuelven al nivel 1)")
        print("   3. Salir del juego")
        while True:
            opcion = input("Elige una opción (1, 2 o 3): ").strip()
            if opcion in ("1", "2", "3"):
                return opcion
            print("Ese número no vale, prueba otra vez.")
