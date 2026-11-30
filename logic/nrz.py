class NRZ:
    @staticmethod
    def encode(bits: str) -> list:
        if not bits or any(bit not in "01" for bit in bits):
            raise ValueError("Informe uma sequencia binaria valida.")
        return [1 if bit == "1" else -1 for bit in bits]

    @staticmethod
    def decode(signal: list) -> str:
        if not signal or any(level not in (-1, 1) for level in signal):
            raise ValueError("Informe niveis -1 ou +1.")
        return "".join("1" if level == 1 else "0" for level in signal)
