# Roteiro da apresentacao (15 minutos)

1. **Capa (20s)** - Disciplina, objetivo e autor.
2. **Objetivo (45s)** - Cadeia de transmissao digital e BER.
3. **Arquitetura (1min)** - ASCII -> codificacao -> modulacao -> AWGN -> demodulacao -> decodificacao.
4. **Bits ASCII (45s)** - Mostrar HELLO WORLD em binario.
5. **Manchester e NRZ-L (1min)** - Diferenca entre codificacao de linha e FEC.
6. **BPSK, QPSK e 16-QAM (1min30s)** - Comparar bits/simbolo, posicoes no diagrama.
7. **AWGN (1min)** - Es/N0 e dispersao dos pontos.
8. **Recepcao e BER (1min)** - Comparar bits enviados e recuperados.
9. **Graficos e testes (2min)** - BER x Eb/N0: comparar energia por bit util.
10. **Eficiencia espectral (1min)** - bits/s/Hz no modelo ideal.
11. **Demonstracao (4min)** - Sem ruido, ruido alto, modulacoes e experimento.
12. **Conclusao (40s)** - Compromisso entre robustez e eficiencia, limitacoes.

**Plano B**: caso o navegador nao abra, executar `python main.py` e mostrar `resultados/ber_comparacao.png`.

**Cuidado**: BER igual a zero em uma amostra finita nao demonstra que o canal tem BER real zero.
