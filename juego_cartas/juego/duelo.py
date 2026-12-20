"""La clase Duelo: el combate de 1 carta contra 1 carta."""

from cartas.carta_base import DAÑO_VENENO


class Duelo:
    """Duelo de 1 contra 1 entre dos cartas. Ataca primero carta_a.

    Cuando una carta gana el duelo, sube de nivel.
    """

    def __init__(self, carta_a, carta_b):
        self.carta_a = carta_a   # La carta que ataca primero
        self.carta_b = carta_b

    def empezar(self):
        """Lucha el duelo completo. Devuelve la carta que sobrevive.

        Devuelve None si las dos cartas han muerto.
        """
        print(f"\n>> DUELO: {self.carta_a} contra {self.carta_b}")
        while self.carta_a.esta_viva() and self.carta_b.esta_viva():
            self.turno_de(self.carta_a, self.carta_b)
            if not self.carta_b.esta_viva():
                break
            self.turno_de(self.carta_b, self.carta_a)

        ganadora = self.ganadora()
        if ganadora is None:
            print(">> ¡Doble K.O.! Las dos cartas han caído")
        else:
            print(f">> {ganadora} GANA EL DUELO")
            ganadora.subir_nivel()
        return ganadora

    def ganadora(self):
        """Devuelve la carta que sigue viva (o None si murieron las dos)."""
        if self.carta_a.esta_viva():
            return self.carta_a
        if self.carta_b.esta_viva():
            return self.carta_b
        return None

    def turno_de(self, carta, enemigo):
        """Un turno de una carta: primero sufre el veneno y luego ataca."""
        if carta.veneno > 0:
            carta.vida = max(0, carta.vida - DAÑO_VENENO)
            carta.veneno -= 1
            print(f"   [Veneno] {carta.nombre} sufre {DAÑO_VENENO} de daño "
                  f"(le queda {carta.vida}/{carta.vida_max})")
            if not carta.esta_viva():
                return
        if carta.aturdido:
            carta.aturdido = False
            print(f"   [Aturdido] {carta.nombre} pierde el turno")
            return
        carta.atacar(enemigo)
