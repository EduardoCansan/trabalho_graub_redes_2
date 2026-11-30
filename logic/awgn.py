import math
import random


class AWGN:
    @staticmethod
    def transmit(symbols, snr_db, seed=None):
        """Canal complexo AWGN com Es nominal = 1 e SNR = Es/N0."""
        if not symbols or any(not math.isfinite(complex(s).real) or not math.isfinite(complex(s).imag) for s in symbols):
            raise ValueError("Informe simbolos finitos.")
        if not math.isfinite(snr_db) or not -100 <= snr_db <= 100:
            raise ValueError("SNR deve estar entre -100 e 100 dB.")
        snr = 10 ** (snr_db / 10)
        sigma = math.sqrt(1 / (2 * snr))
        rng = random.Random(seed)
        return [s + complex(rng.gauss(0, sigma), rng.gauss(0, sigma)) for s in symbols]
