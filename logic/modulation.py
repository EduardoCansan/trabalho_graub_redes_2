import math


class Modulation:
    @classmethod
    def encode(cls, bits):
        if not isinstance(bits, str) or not bits or any(b not in "01" for b in bits):
            raise ValueError("Informe bits validos.")
        if len(bits) % cls.width:
            raise ValueError(f"A quantidade de bits deve ser multipla de {cls.width}.")
        return [cls.mapping[bits[i:i + cls.width]] for i in range(0, len(bits), cls.width)]

    @classmethod
    def decode(cls, symbols):
        if not symbols or any(not math.isfinite(complex(s).real) or not math.isfinite(complex(s).imag) for s in symbols):
            raise ValueError("Informe simbolos finitos.")
        return "".join(min(cls.mapping, key=lambda b: abs(s - cls.mapping[b])) for s in symbols)
