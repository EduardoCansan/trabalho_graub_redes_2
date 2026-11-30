from math import sqrt
from logic.modulation import Modulation

# Gray: vizinhos em cada eixo diferem em um bit.
levels = {"00": -3, "01": -1, "11": 1, "10": 3}


class QAM16(Modulation):
    width = 4
    mapping = {a+b: complex(x, y)/sqrt(10)
               for a, x in levels.items() for b, y in levels.items()}
