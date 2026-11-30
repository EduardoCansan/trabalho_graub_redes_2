from rich.console import Console
from rich.table import Table
from logic.ascii import ASCII
from logic.nrz import NRZ
from logic.manchester import Manchester
from logic.bpsk import BPSK
from logic.qpsk import QPSK
from logic.qam import QAM16
from logic.awgn import AWGN
from logic.transmission import Transmission
import csv
import math
from datetime import datetime
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

console = Console()


def menu(title, options):
    table = Table(title=title, min_width=54)
    table.add_column("Opcao", style="cyan")
    table.add_column("Acao", style="green")
    for key, label in options:
        table.add_row(key, label)
    while True:
        console.print(table)
        choice = input("Escolha uma opcao: ").strip()
        if choice in dict(options):
            return choice
        console.print("[red]Opcao invalida.[/red]")


def operation_menu(modulation=False):
    first, second = ("Modular", "Demodular") if modulation else ("Codificar", "Decodificar")
    return menu("Selecione a operacao", [("1", first), ("2", second), ("3", "Simular ambos"), ("0", "Voltar")])


def input_menu():
    return menu("Selecione o tipo de entrada", [("1", "Bits"), ("2", "Texto ASCII"), ("0", "Voltar")])


def show_results(rows):
    table = Table(title="Resultados", min_width=54)
    table.add_column("Informacao")
    table.add_column("Valor", overflow="fold")
    for key, value in rows:
        table.add_row(str(key), str(value))
    console.print(table)


def format_symbols(symbols):
    return " ".join(f"{s.real:.4f}{s.imag:+.4f}j" for s in symbols)




def mostrar_menu():
    tabela = Table(title="ASCII", min_width=54)
    tabela.add_column("Opcao", style="cyan")
    tabela.add_column("Acao", style="green")
    tabela.add_row("1", "Codificar: texto para bits")
    tabela.add_row("2", "Decodificar: bits para texto")
    tabela.add_row("3", "Simular ambos")
    tabela.add_row("0", "Voltar")
    console.print(tabela)


def mostrar_tabela(texto: str):
    tabela = Table(title="\nConversao de caracteres")
    tabela.add_column("Caractere")
    tabela.add_column("Decimal")
    tabela.add_column("Binario (8 bits)")
    for caractere in texto:
        tabela.add_row(
            repr(caractere),
            str(ord(caractere)),
            format(ord(caractere), "08b"),
        )
    console.print(tabela)


def ascii_menu():
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "0":
            console.print()
            return

        try:
            if opcao in ("1", "3"):
                texto = input("Mensagem ASCII (sem acentos): ")
                bits = ASCII.encode(texto)
                mostrar_tabela(texto)
                console.print(f"Bits gerados: {bits}")
                console.print(f"Quantidade de bits: {len(bits)}")
                if opcao == "3":
                    console.print("Mensagem recuperada:", repr(ASCII.decode(bits)))
            elif opcao == "2":
                bits = input("Digite os bits (multiplos de 8): ").strip()
                texto = ASCII.decode(bits)
                console.print(f"Mensagem recuperada: {texto!r}")
                mostrar_tabela(texto)
            else:
                console.print("[red]Opcao invalida.[/red]")
        except ValueError as erro:
            console.print(f"[yellow]Erro: {erro}[/yellow]")

        console.print()


def line_menu():
    while True:
        option = menu("Codificacao de linha", [("1", "NRZ-L"), ("2", "Manchester"), ("0", "Voltar")])
        if option == "0":
            return
        if option not in ("1", "2"):
            console.print("[red]Opcao invalida.[/red]")
            continue
        algorithm = NRZ if option == "1" else Manchester
        try:
            mode = operation_menu()
            if mode == "0":
                continue
            if mode in ("1", "3"):
                kind = input_menu()
                if kind == "0":
                    continue
                if kind == "1":
                    bits = input("Bits: ").strip()
                elif kind == "2":
                    bits = ASCII.encode(input("Mensagem ASCII: "))
                else:
                    raise ValueError("Opcao invalida.")
                signal = algorithm.encode(bits)
                console.print("Bits originais:", bits)
                console.print("Sinal:", " ".join(f"{x:+d}" for x in signal))
                console.print("Quantidade de bits:", len(bits))
                console.print("Quantidade de niveis:", len(signal))
                if mode == "3":
                    recovered = algorithm.decode(signal)
                    console.print("Bits recuperados:", recovered)
                    if kind == "2":
                        console.print("Mensagem recuperada:", repr(ASCII.decode(recovered)))
            elif mode == "2":
                signal = [int(x) for x in input("Niveis separados por espaco: ").split()]
                console.print("Bits recuperados:", algorithm.decode(signal))
            else:
                raise ValueError("Opcao invalida.")
        except ValueError as error:
            console.print(f"[yellow]Erro: {error}[/yellow]")
        console.print()


def modulation_menu():
    while True:
        option = menu("Modulacao", [("1", "BPSK"), ("2", "QPSK"), ("3", "16-QAM"), ("0", "Voltar")])
        if option == "0":
            return
        algorithm = {"1": BPSK, "2": QPSK, "3": QAM16}[option]
        mode = operation_menu(modulation=True)
        if mode == "0":
            continue
        try:
            if mode in ("1", "3"):
                kind = input_menu()
                if kind == "0":
                    continue
                bits = input("Bits: ").strip() if kind == "1" else ASCII.encode(input("Mensagem ASCII: "))
                symbols = algorithm.encode(bits)
                rows = [("Bits originais", bits), ("Simbolos (I+Qj)", format_symbols(symbols)), ("Quantidade de bits", len(bits)), ("Quantidade de simbolos", len(symbols))]
                if mode == "3":
                    recovered = algorithm.decode(symbols)
                    rows.append(("Bits recuperados", recovered))
                    if kind == "2":
                        rows.append(("Mensagem recuperada", repr(ASCII.decode(recovered))))
                show_results(rows)
            else:
                symbols = [complex(s) for s in input("Simbolos separados por espaco (ex: 1+0j): ").split()]
                console.print("Bits recuperados:", algorithm.decode(symbols))
        except ValueError as error:
            console.print(f"[yellow]Erro: {error}[/yellow]")
        console.print()


def channel_menu():
    while True:
        option = menu("Canal AWGN", [("1", "BPSK"), ("2", "QPSK"), ("3", "16-QAM"), ("0", "Voltar")])
        if option == "0":
            return
        algorithm = {"1": BPSK, "2": QPSK, "3": QAM16}[option]
        kind = input_menu()
        if kind == "0":
            continue
        try:
            bits = input("Bits: ").strip() if kind == "1" else ASCII.encode(input("Mensagem ASCII: "))
            symbols = algorithm.encode(bits)
            channel = menu("Selecione o canal", [("1", "Com ruido AWGN"), ("2", "Sem ruido"), ("0", "Voltar")])
            if channel == "0":
                continue
            if channel == "1":
                snr = float(input("Es/N0 em dB: "))
                seed = int(input("Semente (ex: 42): "))
                received = AWGN.transmit(symbols, snr, seed)
                reference = f"{snr} dB | semente {seed}"
            else:
                received = symbols.copy()
                reference = "Sem ruido"
            recovered = algorithm.decode(received)
            errors = sum(a != b for a, b in zip(bits, recovered))
            rows = [("Canal", reference), ("Bits originais", bits),
                    ("Simbolos enviados", format_symbols(symbols)),
                    ("Simbolos recebidos", format_symbols(received)),
                    ("Bits recuperados", recovered), ("Quantidade de bits", len(bits)),
                    ("Quantidade de simbolos", len(symbols)), ("Bits incorretos", errors),
                    ("BER observada", f"{errors / len(bits):.2%}")]
            if kind == "2":
                try:
                    message = repr(ASCII.decode(recovered))
                except ValueError:
                    message = "Bytes recebidos fora da tabela ASCII"
                rows.append(("Mensagem recuperada", message))
            show_results(rows)
        except ValueError as error:
            console.print(f"[yellow]Erro: {error}[/yellow]")


def transmission_menu():
    while True:
        kind = input_menu()
        if kind == "0":
            return
        try:
            bits = input("Bits: ").strip() if kind == "1" else ASCII.encode(input("Mensagem ASCII: "))
            line = menu("Codificacao", [("1", "NRZ-L"), ("2", "Manchester"), ("0", "Voltar")])
            if line == "0":
                continue
            mod = menu("Selecione a modulacao", [("1", "BPSK"), ("2", "QPSK"), ("3", "16-QAM"), ("0", "Voltar")])
            if mod == "0":
                continue
            channel = menu("Selecione o canal", [("1", "Com ruido AWGN"), ("2", "Sem ruido"), ("0", "Voltar")])
            if channel == "0":
                continue
            snr = float(input("Es/N0 em dB: ")) if channel == "1" else None
            seed = int(input("Semente (ex: 42): ")) if channel == "1" else None
            coding = {"1": NRZ, "2": Manchester}[line]
            modulation = {"1": BPSK, "2": QPSK, "3": QAM16}[mod]
            r = Transmission.run(bits, coding, modulation, snr, seed)
            rows = [
                ("Codificacao", "NRZ-L" if line == "1" else "Manchester"),
                ("Modulacao", {"1": "BPSK", "2": "QPSK", "3": "16-QAM"}[mod]),
                ("Canal", "Sem ruido" if snr is None else f"{snr} dB | semente {seed}"),
                ("Bits originais", bits),
                ("Niveis enviados", " ".join(map(str, r["levels"]))),
                ("Bits de linha", r["coded"]),
                ("Bits de preenchimento", r["padding"]),
                ("Simbolos enviados", format_symbols(r["symbols"])),
                ("Simbolos recebidos", format_symbols(r["received"])),
                ("Niveis recuperados", " ".join(map(str, r["received_levels"]))),
                ("Bits recuperados", r["recovered"]),
                ("Quantidade de bits uteis", len(bits)),
                ("Quantidade de niveis", len(r["levels"])),
                ("Quantidade de simbolos", len(r["symbols"])),
                ("Pares Manchester invalidos", r["invalid"]),
                ("Erros de linha", r["coded_errors"]),
                ("BER de linha", f'{r["coded_ber"]:.2%}'),
                ("Bits uteis incorretos", r["errors"]),
                ("BER final", f'{r["ber"]:.2%}'),
                ("Eficiencia ideal (bit/s/Hz)", r["efficiency"]),
                ("Bits uteis por simbolo (com padding)", r["effective"]),
            ]
            if kind == "2":
                try:
                    message = repr(ASCII.decode(r["recovered"]))
                except ValueError:
                    message = "Bytes recebidos fora da tabela ASCII"
                rows.append(("Mensagem recuperada", message))
            show_results(rows)
        except ValueError as error:
            console.print(f"[yellow]Erro: {error}[/yellow]")


def validate_parameters(quantity, start, end, step, seed):
    if quantity <= 0:
        raise ValueError("A quantidade de bits deve ser maior que zero.")
    if start > end:
        raise ValueError("O SNR inicial deve ser menor ou igual ao SNR final.")
    if step <= 0:
        raise ValueError("O passo deve ser maior que zero.")
    if seed < 0:
        raise ValueError("A semente deve ser maior ou igual a zero.")


def simulate(quantity=100000, start=-5, end=20, step=1, seed=42, reference="Es/N0"):
    validate_parameters(quantity, start, end, step, seed)
    if reference not in ("Es/N0", "Eb/N0"):
        raise ValueError("Referencia invalida")
    rng = np.random.default_rng(seed)
    bits = "".join(map(str, rng.integers(0, 2, quantity)))
    rows = []
    for coding_name, coding in [("NRZ-L", NRZ), ("Manchester", Manchester)]:
        for mod_name, modulation in [("BPSK", BPSK), ("QPSK", QPSK), ("16-QAM", QAM16)]:
            efficiency = modulation.width / (2 if coding is Manchester else 1)
            effective = quantity / math.ceil(quantity / efficiency)
            for snr in range(start, end + 1, step):
                es = snr if reference == "Es/N0" else snr + 10 * math.log10(effective)
                result = Transmission.run(bits, coding, modulation, es, seed)
                rows.append({
                    "codificacao": coding_name, "modulacao": mod_name,
                    "referencia": reference, "snr_db": snr,
                    "es_n0_db": es, "eb_n0_db": es - 10 * math.log10(effective),
                    "semente": seed, "bits": quantity,
                    "bits_linha": len(result["coded"]), "simbolos": len(result["symbols"]),
                    "erros_linha": result["coded_errors"], "ber_linha": result["coded_ber"],
                    "erros": result["errors"], "ber": result["ber"],
                    "pares_invalidos": result["invalid"],
                    "eficiencia": result["efficiency"], "bits_uteis_por_simbolo": result["effective"],
                })
    return rows


def save_results(rows, destination=None):
    if destination is None:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        destination = f"resultados/experimento_{stamp}.csv"
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return path


def show_comparison(rows):
    table = Table(title="Comparacao de desempenho")
    for name in ["Codificacao", "Modulacao", f"{rows[0]['referencia']} (dB)", "Erros", "BER linha", "BER final", "Eficiencia"]:
        table.add_column(name)
    for row in rows:
        table.add_row(row["codificacao"], row["modulacao"], str(row["snr_db"]),
                      str(row["erros"]), f'{row["ber_linha"]:.4%}',
                      f'{row["ber"]:.4%}', str(row["eficiencia"]))
    console.print(table)


def comparison_menu():
    while True:
        choice = menu("Comparacao de desempenho", [("1", "Simulacao padrao"), ("2", "Simulacao personalizada"), ("0", "Voltar")])
        if choice == "0":
            return
        try:
            if choice == "1":
                quantity, start, end, step, seed = 100000, -5, 20, 1, 42
                reference = "Es/N0"
            else:
                quantity = int(input("Quantidade de bits: "))
                start = int(input("SNR inicial (dB): "))
                end = int(input("SNR final (dB): "))
                step = int(input("Passo (dB): "))
                seed = int(input("Semente: "))
                validate_parameters(quantity, start, end, step, seed)
                ref = menu("Referencia energetica", [("1", "Es/N0 (padrao)"), ("2", "Eb/N0 util"), ("0", "Voltar")])
                if ref == "0":
                    continue
                reference = "Es/N0" if ref == "1" else "Eb/N0"
            count = ((end - start) // step + 1) * 6
            console.print(f"Serão realizadas {count} simulacoes com {quantity} bits cada ({reference}).")
            rows = simulate(quantity, start, end, step, seed, reference)
            show_comparison(rows)
            path = save_results(rows)
            console.print(f"Resultados: {path} | {len(rows)} simulacoes | {rows[0]['referencia']}")
        except (ValueError, OSError) as error:
            console.print(f"[yellow]Erro: {error}[/yellow]")


def load_results(path):
    with Path(path).open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    if not rows or not {"codificacao", "modulacao", "referencia", "snr_db", "ber", "eficiencia"} <= rows[0].keys():
        raise ValueError("CSV vazio ou incompatível com a comparacao de desempenho.")
    if len({r["referencia"] for r in rows}) != 1:
        raise ValueError("Selecione um experimento com uma única referência energética.")
    return rows


def select_results():
    paths = sorted(Path("resultados").glob("experimento*.csv"), reverse=True)
    if not paths:
        raise ValueError("Execute a comparacao de desempenho primeiro para gerar um CSV.")
    choice = menu("Selecione o experimento", [(str(i), p.name) for i, p in enumerate(paths, 1)] + [("0", "Voltar")])
    return None if choice == "0" else load_results(paths[int(choice) - 1])


def plot_ber(rows):
    fig, ax = plt.subplots(figsize=(10, 6))
    for coding in ("NRZ-L", "Manchester"):
        for modulation in ("BPSK", "QPSK", "16-QAM"):
            group = sorted((r for r in rows if r["codificacao"] == coding and r["modulacao"] == modulation), key=lambda r: float(r["snr_db"]))
            if group:
                ax.plot([float(r["snr_db"]) for r in group], [100 * float(r["ber"]) for r in group], marker="o", linestyle="-" if coding == "NRZ-L" else "--", label=f"{coding} + {modulation}")
    ax.set(xlabel=f'{rows[0]["referencia"]} (dB)', ylabel="BER final (%)", title="Taxa de erro de bits")
    ax.grid(alpha=.3)
    ax.legend()
    return fig


def plot_efficiency(rows):
    fig, ax = plt.subplots(figsize=(9, 5))
    names = ["BPSK", "QPSK", "16-QAM"]
    x = np.arange(3)
    for coding, offset in (("NRZ-L", -.18), ("Manchester", .18)):
        values = {r["modulacao"]: float(r["eficiencia"]) for r in rows if r["codificacao"] == coding}
        bars = ax.bar(x + offset, [values.get(n, np.nan) for n in names], .36, label=coding)
        ax.bar_label(bars, fmt="%.1f")
    ax.set(xticks=x, xticklabels=names, ylabel="bit/s/Hz", title="Eficiência espectral ideal")
    ax.legend()
    return fig


def plot_constellations(snr, seed=42):
    rng = np.random.default_rng(seed)
    bits = "".join(map(str, rng.integers(0, 2, 4000)))
    fig, axes = plt.subplots(2, 3, figsize=(12, 8))
    for col, (name, modulation) in enumerate((("BPSK", BPSK), ("QPSK", QPSK), ("16-QAM", QAM16))):
        result = Transmission.run(bits, NRZ, modulation, snr, seed)
        ideal = np.asarray(list(modulation.mapping.values()))
        for row, (label, values) in enumerate((("Sem ruído", result["symbols"]), (f"Es/N0 = {snr:g} dB", result["received"]))):
            ax = axes[row, col]
            points = np.asarray(values)
            ax.scatter(points.real, points.imag, s=8, alpha=.25)
            ax.scatter(ideal.real, ideal.imag, marker="x", color="black", label="Ideal")
            ax.set(title=f"{name} — {label}", xlabel="I", ylabel="Q")
            ax.set_aspect("equal", adjustable="box")
            ax.grid(alpha=.3)
        limit = max(1.2, np.max(np.abs(np.asarray(result["received"]).real)), np.max(np.abs(np.asarray(result["received"]).imag))) * 1.1
        for ax in axes[:, col]:
            ax.set(xlim=(-limit, limit), ylim=(-limit, limit))
    fig.suptitle("Constelações — NRZ-L")
    return fig


def plot_signals(bits):
    fig, axes = plt.subplots(2, 1, figsize=(10, 5), sharex=True)
    for ax, (name, coding, factor) in zip(axes, (("NRZ-L", NRZ, 1), ("Manchester", Manchester, 2))):
        levels = coding.encode(bits)
        ax.step(np.arange(len(levels) + 1) / factor, levels + [levels[-1]], where="post")
        ax.set(title=name, ylabel="Nível", ylim=(-1.5, 1.7), yticks=[-1, 1])
        for i, bit in enumerate(bits):
            ax.axvline(i, color="gray", alpha=.25)
            ax.text(i + .5, 1.35, bit, ha="center")
    axes[-1].set(xlabel="Tempo (períodos de bit)", xlim=(0, len(bits)))
    return fig


def save_plot(fig, name):
    folder = Path("resultados/graficos")
    folder.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    path = folder / f"{name}_{stamp}.png"
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    console.print(f"Gráfico salvo: {path}")
    plt.show()
    plt.close(fig)


def graphs_menu():
    while True:
        choice = menu("Graficos", [("1", "Gráfico BER"), ("2", "Eficiência espectral"), ("3", "Constelações"), ("4", "Sinais NRZ-L e Manchester"), ("0", "Voltar")])
        if choice == "0":
            return
        try:
            if choice in ("1", "2"):
                rows = select_results()
                if rows is None:
                    continue
                if choice == "1":
                    save_plot(plot_ber(rows), "ber")
                else:
                    save_plot(plot_efficiency(rows), "eficiencia")
            elif choice == "3":
                snr = float(input("Es/N0 em dB: "))
                seed = int(input("Semente (ex: 42): "))
                if not np.isfinite(snr) or seed < 0:
                    raise ValueError("Informe Es/N0 finito e semente não negativa.")
                save_plot(plot_constellations(snr, seed), "constelacoes")
            else:
                bits = input("Bits (ex: 10110, até 32 bits): ").strip()
                if len(bits) > 32:
                    raise ValueError("Informe até 32 bits para facilitar a visualização.")
                save_plot(plot_signals(bits), "sinais")
        except (ValueError, OSError) as error:
            console.print(f"[yellow]Erro: {error}[/yellow]")


def main():
    options = [("1", "Conversao ASCII"), ("2", "Codificacao de linha"), ("3", "Modulacao digital"), ("4", "Canal AWGN"), ("5", "Transmissao completa"), ("6", "Comparacao de desempenho"), ("7", "Graficos"), ("0", "Sair")]
    actions = {"1": ascii_menu, "2": line_menu, "3": modulation_menu, "4": channel_menu, "5": transmission_menu, "6": comparison_menu, "7": graphs_menu}
    while True:
        choice = menu("Trabalho II - Redes de Computadores", options)
        if choice == "0":
            return
        actions[choice]()


if __name__ == "__main__":
    main()
