"""Conversao de mensagens ASCII para sequencias binarias de 8 bits.

Mesmo padrao de classes com encode/decode usado no projeto anterior.
"""


class ASCII:
    @staticmethod
    def encode(text: str) -> str:
        """Recebe um texto ASCII e devolve uma string com 0 e 1."""
        if not isinstance(text, str) or not text:
            raise ValueError("Digite uma mensagem ASCII nao vazia.")

        try:
            dados = text.encode("ascii")
        except UnicodeEncodeError as erro:
            raise ValueError("Utilize apenas caracteres ASCII (sem acentos).") from erro

        # Cada caractere ASCII ocupa um byte de 8 bits na nossa representacao.
        return "".join(format(valor, "08b") for valor in dados)

    @staticmethod
    def decode(bits: str) -> str:
        """Recebe bits em grupos de 8 e recupera o texto ASCII."""
        if not isinstance(bits, str) or not bits:
            raise ValueError("Digite uma sequencia binaria nao vazia.")
        if any(bit not in "01" for bit in bits):
            raise ValueError("A sequencia deve conter apenas 0 e 1.")
        if len(bits) % 8 != 0:
            raise ValueError("A quantidade de bits deve ser multipla de 8.")

        # Separa os bits em bytes, assim como as codewords do projeto antigo.
        bytes_recebidos = bytes(
            int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)
        )
        try:
            return bytes_recebidos.decode("ascii")
        except UnicodeDecodeError as erro:
            raise ValueError("A sequencia contem bytes fora da tabela ASCII.") from erro
