class Manchester:
    @staticmethod
    def encode(bits: str) -> list:
        if not bits or any(bit not in "01" for bit in bits):
            raise ValueError("Informe uma sequencia binaria valida.")
        signal = []
        for bit in bits:
            signal.extend([1, -1] if bit == "1" else [-1, 1])
        return signal

    @staticmethod
    def decode(signal: list) -> str:
        if not signal or len(signal) % 2 != 0:
            raise ValueError("Informe pares completos de niveis.")
        bits = ""
        for i in range(0, len(signal), 2):
            pair = list(signal[i:i + 2])
            if pair == [1, -1]:
                bits += "1"
            elif pair == [-1, 1]:
                bits += "0"
            else:
                raise ValueError("Par Manchester invalido.")
        return bits
