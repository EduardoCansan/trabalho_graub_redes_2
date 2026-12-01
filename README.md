# Simulador de Transmissão Digital

Projeto desenvolvido para o **Trabalho II da disciplina de Redes de Computadores**. A aplicação simula, pelo terminal, as principais etapas de uma transmissão digital e permite comparar a taxa de erro de bits (BER) e a eficiência espectral de diferentes combinações de codificação e modulação.

## Fluxo da simulação

```text
Texto ASCII ou bits
        ↓
Codificação de linha (NRZ-L ou Manchester)
        ↓
Modulação digital (BPSK, QPSK ou 16-QAM)
        ↓
Canal com ou sem ruído AWGN
        ↓
Demodulação e decodificação
        ↓
Mensagem recuperada, BER e eficiência
```

## Funcionalidades

- conversão entre texto ASCII e sequências binárias;
- codificação e decodificação NRZ-L e Manchester;
- modulação e demodulação BPSK, QPSK e 16-QAM;
- transmissão por canal ideal ou com ruído branco gaussiano aditivo (AWGN);
- simulação completa do transmissor ao receptor;
- comparação de BER usando `Es/N0` ou `Eb/N0`;
- cálculo da eficiência espectral ideal;
- geração de gráficos de BER, eficiência, constelações e sinais de linha;
- exportação dos experimentos em CSV.

## Requisitos

- Python 3.10 ou superior recomendado;
- NumPy;
- Matplotlib;
- Rich.

As versões aceitas das bibliotecas estão definidas em [`requirements.txt`](requirements.txt).

## Instalação

Clone o repositório e entre na pasta do projeto:

```bash
git clone https://github.com/EduardoCansan/trabalho_graub_redes_2.git
cd trabalho_graub_redes_2
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente no Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

No Linux ou macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Execução

Inicie o menu interativo com:

```bash
python main.py
```

O menu principal oferece as seguintes operações:

| Opção | Operação |
|---:|---|
| 1 | Conversão ASCII |
| 2 | Codificação de linha |
| 3 | Modulação digital |
| 4 | Canal AWGN |
| 5 | Transmissão completa |
| 6 | Comparação de desempenho |
| 7 | Geração de gráficos |
| 0 | Encerrar |

As entradas em texto aceitam apenas caracteres da tabela ASCII, sem acentos. Nas simulações com ruído, a semente permite repetir o mesmo experimento.

## Experimentos e gráficos

A comparação de desempenho avalia as seis combinações entre:

- **codificação:** NRZ-L e Manchester;
- **modulação:** BPSK, QPSK e 16-QAM.

A simulação padrão utiliza 100.000 bits, `Es/N0` de -5 dB a 20 dB e semente 42. Também é possível definir a quantidade de bits, o intervalo de SNR, o passo, a semente e a referência energética.

Os resultados são gravados em:

```text
resultados/
├── experimento_*.csv
└── graficos/
    ├── ber_*.png
    ├── constelacoes_*.png
    ├── eficiencia_*.png
    └── sinais_*.png
```

Os gráficos de BER e eficiência dependem de um CSV criado anteriormente pela opção **Comparação de desempenho**. Já os gráficos de constelações e sinais podem ser gerados diretamente.

> Arquivos de vídeo produzidos durante demonstrações podem ultrapassar o limite de 100 MB do GitHub. Mantenha-os fora do histórico do Git ou utilize Git LFS.

## Estrutura do projeto

```text
.
├── main.py                 # Interface, experimentos e gráficos
├── requirements.txt        # Dependências do projeto
├── logic/
│   ├── ascii.py            # Conversão ASCII
│   ├── nrz.py              # Codificação NRZ-L
│   ├── manchester.py       # Codificação Manchester
│   ├── bpsk.py             # Modulação BPSK
│   ├── qpsk.py             # Modulação QPSK
│   ├── qam.py              # Modulação 16-QAM
│   ├── awgn.py             # Canal AWGN
│   ├── modulation.py       # Operações comuns às modulações
│   └── transmission.py     # Cadeia completa de transmissão
├── docs/                   # Relatório, apresentação e roteiro
└── resultados/             # CSVs, gráficos e demais saídas
```

## Observações sobre o modelo

- BPSK, QPSK e 16-QAM transportam, respectivamente, 1, 2 e 4 bits por símbolo.
- A codificação Manchester utiliza dois níveis para representar cada bit e, por isso, reduz pela metade a eficiência espectral ideal considerada na simulação.
- A decisão no receptor é feita pelo ponto de constelação mais próximo.
- A eficiência apresentada considera um modelo ideal em que a largura de banda é igual à taxa de símbolos.
- BER igual a zero em uma amostra finita não significa que a taxa de erro real do canal seja nula.

## Documentação complementar

- [Relatório técnico](docs/RELATORIO_TECNICO_V2.pdf)
- [Fonte editável do relatório](docs/RELATORIO_TECNICO_V2_EDITAVEL.pptx)
- [Apresentação](docs/APRESENTACAO_V2.pptx)
- [Apresentação em PDF](docs/APRESENTACAO_V2.pdf)
- [Roteiro de demonstração](docs/GUIA_DEMONSTRACAO.md)
