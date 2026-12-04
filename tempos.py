#!/usr/bin/env python3
"""tempos.py — em que segundo exato cada gráfico tem de se revelar?

Depois de gerar (ou gravar) a narração, transcreva o áudio para uma legenda .srt
(qualquer transcritor serve). Este script procura, na legenda, a palavra-gatilho
de cada [GRÁFICO n: "frase"] do roteiro e diz o tempo em que ela é falada.
É o "segure a revelação até eu dizer isso", com número.

Uso:
  python3 tempos.py meu-episodio.md narracao.srt
  python3 tempos.py meu-episodio.md narracao.srt --previsto 1=12.0 2=40
      (--previsto: onde o gráfico revela HOJE na sua edição; ele diz se está cedo ou tarde)
Sai com 0 se achou todos os gatilhos.
"""
import argparse
import re
import sys

from checar_roteiro import ler, palavras

TEMPO = re.compile(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)")
TOLERANCIA = 0.3  # segundos


def ler_srt(texto):
    """Lista de (palavra_normalizada, segundo). O tempo de cada palavra é interpolado dentro do bloco."""
    saida = []
    for bloco in re.split(r"\n\s*\n", texto.strip()):
        linhas = bloco.strip().splitlines()
        for i, l in enumerate(linhas):
            m = TEMPO.search(l)
            if m:
                g = [int(x) for x in m.groups()]
                ini = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
                fim = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
                ps = palavras(" ".join(linhas[i + 1:]))
                for k, p in enumerate(ps):
                    saida.append((p, ini + (fim - ini) * k / max(len(ps), 1)))
                break
    return saida


def achar(gatilho, srt):
    alvo = palavras(gatilho)
    seq = [p for p, _ in srt]
    k = len(alvo)
    return [srt[i][1] for i in range(len(seq) - k + 1) if k and seq[i:i + k] == alvo]


def fmt(s):
    return f"{int(s // 60):02d}:{s % 60:06.3f}"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("roteiro")
    ap.add_argument("srt")
    ap.add_argument("--previsto", nargs="*", default=[], help="n=segundos, ex.: 1=12.5")
    a = ap.parse_args(argv)
    with open(a.roteiro, encoding="utf-8") as f:
        _, _, graficos, _, _ = ler(f.read())
    with open(a.srt, encoding="utf-8") as f:
        srt = ler_srt(f.read())
    previsto = {}
    for p in a.previsto:
        n, _, s = p.partition("=")
        previsto[int(n)] = float(s)
    if not graficos:
        print("✘ o roteiro não tem [GRÁFICO n: \"frase\"]")
        return 1
    faltou = 0
    for g in graficos:
        ts = achar(g["gatilho"], srt)
        if not ts:
            faltou += 1
            print(f"✘ gráfico {g['n']}: \"{g['gatilho']}\" não foi falado na narração (a fala mudou? atualize o gatilho)")
            continue
        extra = f"  (aparece {len(ts)}x; usei a 1ª)" if len(ts) > 1 else ""
        linha = f"✔ gráfico {g['n']}: revela em {fmt(ts[0])}  ← \"{g['gatilho']}\"{extra}"
        if g["n"] in previsto:
            dif = previsto[g["n"]] - ts[0]
            if dif < -TOLERANCIA:
                linha += f"\n     ! hoje revela {abs(dif):.1f} s CEDO demais: segure até {fmt(ts[0])}"
            elif dif > TOLERANCIA:
                linha += f"\n     ! hoje revela {dif:.1f} s TARDE: adiante para {fmt(ts[0])}"
            else:
                linha += "\n     ok, no tempo certo"
        print(linha)
    return 1 if faltou else 0


if __name__ == "__main__":
    sys.exit(main())
