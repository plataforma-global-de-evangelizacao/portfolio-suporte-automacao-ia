#!/usr/bin/env python3
"""Diagnóstico local de infraestrutura Linux, sem coleta identificável."""
import argparse
import json
import os
import shutil
import sys
from pathlib import Path
from typing import Callable


def ler_memoria(texto: str) -> dict:
    """Disponível segue MemAvailable do kernel; não confundir com MemFree."""
    valores = {}
    for linha in texto.splitlines():
        chave, sep, resto = linha.partition(":")
        if sep and chave in ("MemTotal", "MemAvailable"):
            partes = resto.split()
            if len(partes) != 2 or partes[1] != "kB":
                raise ValueError("unidade de memória inválida")
            valores[chave] = int(partes[0]) * 1024
    total, disponivel = valores["MemTotal"], valores["MemAvailable"]
    if total <= 0 or not 0 <= disponivel <= total:
        raise ValueError("valores de memória inválidos")
    return {"total_bytes": total, "disponivel_bytes": disponivel,
            "uso_estimado_pct": round(100 * (total - disponivel) / total, 1)}


def ler_uptime(texto: str) -> int:
    segundos = float(texto.split()[0])
    if not 0 <= segundos < float("inf"):
        raise ValueError("uptime inválido")
    return int(segundos)


def coletar_cpu() -> dict:
    carga = os.getloadavg()
    return {"cpus_logicas": os.cpu_count(), "carga_media_1_5_15":
            [round(x, 2) for x in carga]}


def coletar_disco() -> dict:
    disco = shutil.disk_usage("/")
    if disco.total <= 0:
        raise ValueError("capacidade de disco inválida")
    return {"total_bytes": disco.total, "usado_bytes": disco.used,
            "livre_bytes": disco.free,
            "uso_pct": round(100 * disco.used / disco.total, 1)}


def coletar(coletas: dict[str, Callable] | None = None) -> dict:
    fontes = coletas if coletas is not None else {
        "cpu": coletar_cpu,
        "memoria": lambda: ler_memoria(Path("/proc/meminfo").read_text()),
        "disco_raiz": coletar_disco,
        "uptime_segundos": lambda: ler_uptime(Path("/proc/uptime").read_text()),
    }
    resultado = {"versao_esquema": 1, "metricas": {}, "indisponiveis": []}
    for nome, obter in fontes.items():
        try:
            resultado["metricas"][nome] = obter()
        except (OSError, ValueError, KeyError, IndexError, OverflowError):
            # Não vazar caminhos, nomes, conteúdo de arquivos ou erros do sistema.
            resultado["metricas"][nome] = None
            resultado["indisponiveis"].append(nome)
    return resultado


def gib(bytes_: int) -> str:
    return f"{bytes_ / (1024 ** 3):.2f} GiB"


def markdown(relatorio: dict) -> str:
    m = relatorio["metricas"]
    linhas = ["# Diagnóstico local Linux", "",
              "| Métrica | Valor |", "|---|---|"]
    cpu = m.get("cpu")
    if cpu is None:
        linhas.append("| CPU | Indisponível |")
    else:
        cargas = " / ".join(str(v) for v in cpu["carga_media_1_5_15"])
        linhas += [f"| CPUs lógicas | {cpu['cpus_logicas'] or 'Indisponível'} |",
                   f"| Carga média (1 / 5 / 15 min) | {cargas} |"]
    memoria = m.get("memoria")
    if memoria is None:
        linhas.append("| Memória | Indisponível |")
    else:
        linhas += [f"| Memória total | {gib(memoria['total_bytes'])} |",
                   f"| Memória disponível | {gib(memoria['disponivel_bytes'])} |",
                   f"| Uso estimado de memória | {memoria['uso_estimado_pct']}% |"]
    disco = m.get("disco_raiz")
    if disco is None:
        linhas.append("| Disco raiz | Indisponível |")
    else:
        linhas += [f"| Disco raiz: total | {gib(disco['total_bytes'])} |",
                   f"| Espaço livre | {gib(disco['livre_bytes'])} |",
                   f"| Uso de disco | {disco['uso_pct']}% |"]
    uptime = m.get("uptime_segundos")
    linhas.append(f"| Tempo em funcionamento | {uptime} s |" if uptime is not None
                  else "| Tempo em funcionamento | Indisponível |")
    if relatorio["indisponiveis"]:
        linhas += ["", "Coleta parcial: " + ", ".join(relatorio["indisponiveis"])]
    linhas += ["", "Carga média não é percentual de CPU. Em contêineres, "
               "os valores podem refletir o ambiente hospedeiro. "
               "O relatório não substitui uma investigação de incidentes.", ""]
    return "\n".join(linhas)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--format", choices=("json", "markdown"), default="markdown",
                        help="formato do relatório, enviado à saída padrão")
    parser.add_argument("--strict", action="store_true",
                        help="retorna código 2 quando uma métrica está indisponível")
    args = parser.parse_args(argv)
    if not sys.platform.startswith("linux"):
        parser.error("este diagnóstico é destinado ao Linux")
    relatorio = coletar()
    if args.format == "json":
        print(json.dumps(relatorio, ensure_ascii=False, indent=2))
    else:
        print(markdown(relatorio), end="")
    return 2 if args.strict and relatorio["indisponiveis"] else 0


if __name__ == "__main__":
    sys.exit(main())
