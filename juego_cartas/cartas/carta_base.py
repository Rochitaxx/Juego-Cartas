"""Clase base Carta y ajustes comunes que afectan a todas las cartas."""

import random

# --- Ajustes generales que afectan a todas las cartas ---
NIVEL_MAX = 10        # Nivel máximo que puede alcanzar una carta
VIDA_POR_NIVEL = 10   # Vida que gana una carta al subir de nivel
DAÑO_POR_NIVEL = 3    # Daño que gana una carta al subir de nivel
PROB_HABILIDAD = 30   # Probabilidad (%) de activar la habilidad al atacar
DAÑO_VENENO = 5       # Daño por turno del veneno del Asesino


class Carta:
    """Clase base de todas las cartas del juego.

    Guarda lo común a cualquier carta: nombre, nivel, vida y daño.
    Cada carta concreta (Dragón, Mago...) hereda de aquí y redefine
    el método habilidad() con su poder especial.
    """

    # Estos datos se redefinen en cada carta concreta:
    nombre = "Carta"
    vida_base = 100
    daño_base = 10
    descripcion = "Sin habilidad"

    def __init__(self):
        self.nivel = 1
        self.vida_max = self.vida_base   # Vida total de la carta
        self.vida = self.vida_max        # Vida actual
        self.daño = self.daño_base
        # Estados especiales que usan algunas habilidades:
        self.escudo = False     # El próximo daño recibido se reduce a la mitad
        self.esquivar = False   # El próximo ataque recibido no hará daño
        self.aturdido = False   # La carta pierde su próximo turno
        self.veneno = 0         # Turnos de veneno que le quedan

    def __str__(self):
        """Texto corto para mostrar la carta: 'Dragón (Nv 3)'."""
        return f"{self.nombre} (Nv {self.nivel})"

    def esta_viva(self):
        """Devuelve True si a la carta todavía le queda vida."""
        return self.vida > 0

    def subir_nivel(self):
        """Sube la carta un nivel (como mucho hasta NIVEL_MAX).

        Cada nivel da +VIDA_POR_NIVEL de vida máxima y +DAÑO_POR_NIVEL
        de daño. Además la carta se cura un poco.
        """
        if self.nivel >= NIVEL_MAX:
            print(f"   * {self.nombre} ya está en el nivel máximo ({NIVEL_MAX})")
            return
        self.nivel += 1
        self.vida_max += VIDA_POR_NIVEL
        self.daño += DAÑO_POR_NIVEL
        self.vida = min(self.vida_max, self.vida + VIDA_POR_NIVEL)
        print(f"   * {self.nombre} SUBE AL NIVEL {self.nivel} "
              f"(vida {self.vida_max}, daño {self.daño})")

    def atacar(self, enemigo):
        """Ataca a otra carta. Puede activar la habilidad especial."""
        daño = self.daño
        if random.randint(1, 100) <= PROB_HABILIDAD:
            daño, texto = self.habilidad(enemigo, daño)
            print(f"   [Habilidad] {texto}")
        daño_final = enemigo.recibir_daño(daño)
        print(f"   {self.nombre} ataca a {enemigo.nombre}: {daño_final} de daño "
              f"(le queda {enemigo.vida}/{enemigo.vida_max} de vida)")

    def habilidad(self, enemigo, daño):
        """Poder especial de la carta.

        Cada carta lo redefine. Recibe el daño del ataque y devuelve
        una tupla: (daño nuevo, texto que explica el efecto).
        """
        return daño, ""

    def recibir_daño(self, daño):
        """Recibe un ataque y pierde vida.

        Si la carta iba a esquivar, no pierde nada. Si tenía escudo,
        el daño se reduce a la mitad. Devuelve el daño final aplicado.
        """
        if self.esquivar:
            print(f"   [Evasión] ¡{self.nombre} esquiva el ataque!")
            self.esquivar = False
            return 0
        if self.escudo:
            daño = daño // 2
            print(f"   [Escudo] el daño contra {self.nombre} se reduce a {daño}")
            self.escudo = False
        self.vida = max(0, self.vida - daño)
        return daño
