#!/usr/bin/env python3
"""ritmo.py — o vídeo está bombando ou é só um canal grande?

Lê um CSV com os vídeos de UM ou mais canais e calcula views por hora no ar.
Para cada vídeo, compara com a mediana dos OUTROS vídeos do mesmo canal.
Assim 300 mil views num canal enorme pode ser normal, e 20 mil num canal
pequeno pode ser o assunto da semana.

CSV (cabeçalho obrigatório): titulo,canal,views,horas
  horas = há quantas horas o vídeo está no ar (ex.: 23 ou 22.5)

Uso:
  python3 ritmo.py exemplos/pesquisa-exemplo.csv
  python3 ritmo.py minha-pesquisa.csv --alvo "parte do título"
  python3 ritmo.py minha-pesquisa.csv --json
Sai com 0 se leu tudo; 1 se o CSV tiver erro.
"""
import argparse
import csv
import json
import statistics
import sys

ACIMA = 1.5   # 1,5x a mediana do canal = acima do normal
ABAIXO = 0.67


def views_num(txt):
    """302000, 302.000, 302,000, 302k, 302 mil, 1,2M → número inteiro de views."""
    t = str(txt).strip().lower().replace(" ", "").replace("_", "")
    for suf, mult in (("mil", 1000), ("k", 1000), ("m", 1_000_000)):
        if t.endswith(suf):
            return float(t[: -len(suf)].replace(",", ".")) * mult
    return float(t.replace(".", "").replace(",", ""))


def horas_num(txt):
    """23, 22.5 ou 22,5 → horas no ar."""
    return float(str(txt).strip().replace(",", "."))


def ler(caminho):
    erros, linhas = [], []
    with open(caminho, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        faltam = {"titulo", "canal", "views", "horas"} - set(r.fieldnames or [])
        if faltam:
            return [], [f"faltam colunas no cabeçalho: {', '.join(sorted(faltam))}"]
        for n, row in enumerate(r, start=2):
            try:
                views, horas = views_num(row["views"]), horas_num(row["horas"])
                if horas <= 0:
                    raise ValueError("horas tem de ser maior que zero")
                linhas.append({"titulo": row["titulo"].strip(), "canal": row["canal"].strip(),
                               "views": views, "horas": horas, "por_hora": views / horas})
            except (ValueError, KeyError) as e:
                erros.append(f"linha {n}: {e}")
    return linhas, erros


def analisar(linhas):
    for v in linhas:
        outros = [o["por_hora"] for o in linhas if o["canal"] == v["canal"] and o is not v]
        if outros:
            med = statistics.median(outros)
            v["mediana_canal"] = med
            v["vezes"] = v["por_hora"] / med if med else None
        else:
            v["mediana_canal"] = None
            v["vezes"] = None
        x = v["vezes"]
        v["leitura"] = ("sem base (só 1 vídeo do canal)" if x is None else
                        "ACIMA do normal do canal" if x >= ACIMA else
                        "abaixo do normal do canal" if x <= ABAIXO else "normal para o canal")
    return linhas


def fmt(n):
    return f"{n:,.0f}".replace(",", ".")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--alvo", help="trecho do título do vídeo que você quer avaliar")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    linhas, erros = ler(a.csv)
    if erros:
        for e in erros:
            print(f"✘ {e}")
        return 1
    analisar(linhas)
    if a.json:
        print(json.dumps(linhas, ensure_ascii=False, indent=2))
        return 0
    alvo = [v for v in linhas if a.alvo and a.alvo.lower() in v["titulo"].lower()]
    ordem = sorted(linhas, key=lambda v: -(v["vezes"] or 0))
    for v in ordem:
        marca = "→" if v in alvo else " "
        vezes = f"{v['vezes']:.1f}x" if v["vezes"] is not None else "  — "
        print(f"{marca} {fmt(v['por_hora']):>8} views/h  {vezes:>5}  {v['canal'][:18]:<18} {v['titulo'][:60]}")
    if a.alvo and not alvo:
        print(f"✘ nenhum título contém: {a.alvo}")
        return 1
    for v in alvo:
        print()
        print(f"Alvo: {v['titulo']}")
        print(f"  {fmt(v['views'])} views em {v['horas']:g} h = {fmt(v['por_hora'])} views por hora")
        if v["mediana_canal"] is not None:
            print(f"  Mediana dos outros vídeos do canal: {fmt(v['mediana_canal'])} views por hora")
            print(f"  Leitura: {v['vezes']:.1f}x — {v['leitura']}")
        else:
            print("  Leitura: sem base — ponha no CSV mais vídeos recentes do mesmo canal")
    return 0


if __name__ == "__main__":
    sys.exit(main())
