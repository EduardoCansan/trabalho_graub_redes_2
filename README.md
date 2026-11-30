# Trabalho II - Redes de Computadores

Simulador de transmissão digital em Python.

```bash
python -m pip install -r requirements.txt
python main.py
```

O menu reúne ASCII, NRZ-L, Manchester, BPSK, QPSK, 16-QAM, AWGN, transmissão completa, comparação de BER e eficiência e gráficos. Execute a comparação antes dos gráficos BER e eficiência. Resultados em `resultados/`.

`main.py` contém menus, experimentos e gráficos. `logic/` contém os algoritmos. A eficiência ideal assume largura de banda igual à taxa de símbolos.
