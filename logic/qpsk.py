from math import sqrt
from logic.modulation import Modulation


class QPSK(Modulation):
    width = 2
    mapping = {a+b: complex(1 if a == "1" else -1, 1 if b == "1" else -1)/sqrt(2)
               for a in "01" for b in "01"}
