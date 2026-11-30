from logic.ascii import ASCII
from logic.manchester import Manchester
from logic.awgn import AWGN


class Transmission:
    @staticmethod
    def run(bits, coding, modulation, snr=None, seed=None):
        levels = coding.encode(bits)
        coded = "".join("1" if level == 1 else "0" for level in levels)
        padding = (-len(coded)) % modulation.width
        symbols = modulation.encode(coded + "0" * padding)
        received = symbols.copy() if snr is None else AWGN.transmit(symbols, snr, seed)
        recovered_coded = modulation.decode(received)[:len(coded)]
        received_levels = [1 if bit == "1" else -1 for bit in recovered_coded]
        invalid = 0
        if coding is Manchester:
            recovered = ""
            for i in range(0, len(received_levels), 2):
                pair = received_levels[i:i + 2]
                try:
                    recovered += coding.decode(pair)
                except ValueError:
                    invalid += 1
                    recovered += "1" if pair[0] == 1 else "0"
        else:
            recovered = coding.decode(received_levels)
        errors = sum(a != b for a, b in zip(bits, recovered))
        coded_errors = sum(a != b for a, b in zip(coded, recovered_coded))
        return {
            "bits": bits, "levels": levels, "coded": coded,
            "padding": padding, "symbols": symbols, "received": received,
            "received_levels": received_levels, "recovered": recovered,
            "invalid": invalid, "errors": errors, "ber": errors / len(bits),
            "coded_errors": coded_errors, "coded_ber": coded_errors / len(coded),
            "efficiency": modulation.width / (2 if coding is Manchester else 1),
            "effective": len(bits) / len(symbols),
        }
