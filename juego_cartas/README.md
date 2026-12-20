# La Batalla de las 10 Cartas

Juego de cartas por turnos para jugar en la consola, escrito en Python
puro (sin librerías externas).

## Cómo jugar

```
python juego_cartas.py
```

(o `python3 juego_cartas.py` según tu sistema)

## Reglas del juego

1. **Formar equipo**: eliges tus 5 cartas una a una, o dejas que el
   juego las elija al azar.
2. **Rival**: te enfrentas a un usuario aleatorio con sus propias
   5 cartas (todas empiezan en nivel 1).
3. **Batalla**: se decide en duelos de 1 contra 1. En cada duelo
   eliges qué carta sale a combatir; el rival envía una al azar.
4. **Habilidades**: al atacar, cada carta tiene un 30% de
   probabilidad de activar su habilidad especial.
5. **Niveles**: cada carta que gana un duelo sube 1 nivel
   (+10 de vida máxima y +3 de daño), hasta el nivel 10.
6. **Entre batallas** tus cartas conservan el nivel (si juegas la
   revancha con el mismo equipo) y se curan por completo.

## Las 10 cartas

| Carta     | Vida | Daño | Habilidad |
|-----------|------|------|-----------|
| Dragón    | 120  | 18   | Aliento de fuego: el ataque causa el doble de daño |
| Caballero | 150  | 13   | Escudo: reduce a la mitad el próximo daño recibido |
| Curandera | 90   | 11   | Luz sanadora: recupera 25 de vida |
| Asesino   | 85   | 15   | Veneno: 5 de daño extra durante 3 turnos |
| Brujo     | 100  | 13   | Robo de vida: se cura tanto daño como causa |
| Golem     | 160  | 14   | Furia de piedra: gana 4 de daño permanente |
| Arquera   | 95   | 14   | Doble flecha: flecha extra con la mitad de daño |
| Vampiro   | 110  | 12   | Hipnosis: reduce en 3 el daño del enemigo |
| Ninja     | 100  | 15   | Evasión: esquiva por completo el próximo ataque |
| Mago      | 80   | 17   | Congelación: el enemigo pierde su próximo turno |

## Estructura del código

```
juego_cartas/
├── juego_cartas.py      # solo arranca el juego
├── cartas/              # las 10 cartas, una clase por archivo
│   ├── __init__.py      #   reúne las cartas en TODAS_LAS_CARTAS
│   ├── carta_base.py    #   clase Carta (base) y ajustes comunes
│   └── dragon.py, ...   #   dragon, caballero, curandera, asesino,
│                        #   brujo, golem, arquera, vampiro, ninja, mago
├── juego/
│   ├── __init__.py
│   ├── equipo.py        # clase Equipo: elegir y gestionar 5 cartas
│   ├── rival.py         # clase Rival: adversario aleatorio
│   ├── duelo.py         # clase Duelo: combate 1 contra 1
│   ├── batalla.py       # clase Batalla: enfrentamiento completo
│   └── menu.py          # clase Menu: arranque y menús
└── README.md
```

- `Carta` (en `cartas/carta_base.py`): clase base con lo común
  (nivel, vida, daño, atacar, subir de nivel, recibir daño).
- Una clase por carta, cada una en su propio archivo dentro de
  `cartas/`, redefiniendo `habilidad()`.
- `Equipo`: crea el equipo (con `Equipo.elegir(nombre)`, a mano o al
  azar) y sabe mostrarse, curarse y decir qué cartas siguen vivas.
- `Rival`: hereda de `Equipo`; se construye solo, con nombre y 5
  cartas al azar.
- `Duelo`: pelea dos cartas hasta que una cae; la ganadora sube nivel.
- `Batalla`: encadena duelos entre dos equipos hasta que uno pierde.
- `Menu`: saluda, forma el equipo y repite batallas hasta que sales.
