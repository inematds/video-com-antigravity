#!/usr/bin/env python3
"""checar_roteiro.py — o roteiro do episódio está pronto para virar vídeo?

Lê o roteiro em Markdown (modelo: modelos/episodio.md) e confere 7 itens, com
nota de 0 a 7, o motivo e como corrigir. Marcações que ele entende:

  texto comum ............ fala (narração)
  [TELA: ...] ............ o que aparece na tela naquele ponto
  [GRÁFICO 1: "frase"] ... gráfico animado; a frase entre aspas é a palavra-gatilho:
                           o gráfico se revela quando a fala chega nela
  [BROLL: ...] ........... buraco entre gráficos que pede um clipe curto (~6 s)
  [RESULTADO: ...] ....... espaço em branco para o resultado que você vai filmar
  linhas com # ........... títulos de seção (não são fala)

Uso:
  python3 checar_roteiro.py modelos/episodio.md
  python3 checar_roteiro.py meu-episodio.md --tempos     # + quando cada gráfico revela (estimado)
  python3 checar_roteiro.py meu-episodio.md --json
Sai com 0 se a nota for >= 6.
"""
import argparse
import json
import re
import sys
import unicodedata

PALAVRAS_POR_MIN = 150
PROIBIDAS = ("imagine", "neste video", "hoje vamos", "voce sabia", "ola", "oi pessoal", "fala galera", "eu fiz")
MARCA = re.compile(r"^\s*\[(TELA|GR[AÁ]FICO|BROLL|RESULTADO)\b[^\]]*\]\s*$", re.I)
GRAFICO = re.compile(r'^\s*\[GR[AÁ]FICO\s*(\d+)\s*:\s*[“"](.+?)[”"]\s*\]', re.I)


def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w\s]", " ", t)


def palavras(t):
    return norm(t).split()


def ler(texto):
    fala, telas, graficos, brolls, resultados = [], [], [], [], []
    for n, linha in enumerate(texto.splitlines(), 1):
        s = linha.strip()
        if not s or s.startswith("#") or s.startswith(">") or s.startswith("<!--") or s.startswith("---"):
            continue
        g = GRAFICO.match(s)
        if g:
            graficos.append({"n": int(g.group(1)), "gatilho": g.group(2).strip(), "linha": n})
            continue
        if MARCA.match(s):
            tipo = norm(s[1:].split(":")[0]).strip()
            alvo = {"tela": telas, "broll": brolls, "resultado": resultados}.get(tipo)
            if alvo is not None:
                alvo.append({"linha": n, "texto": s})
            continue
        if s.startswith("[") and s.endswith("]"):
            continue
        fala.append({"linha": n, "texto": s})
    return fala, telas, graficos, brolls, resultados


def achar(gatilho, fala_palavras):
    alvo = palavras(gatilho)
    if not alvo:
        return []
    k = len(alvo)
    return [i for i in range(len(fala_palavras) - k + 1) if fala_palavras[i:i + k] == alvo]


def checar(texto, min_min=2.0, max_min=15.0):
    fala, telas, graficos, brolls, resultados = ler(texto)
    fp = [p for f in fala for p in palavras(f["texto"])]
    minutos = len(fp) / PALAVRAS_POR_MIN
    itens = []

    def item(n, nome, ok, motivo, corrigir):
        itens.append({"n": n, "nome": nome, "ok": ok, "motivo": motivo, "corrigir": corrigir})

    # 1. gancho
    if not fala:
        item(1, "Gancho curto e direto", False, "não há fala no roteiro", "Escreva a narração como texto comum.")
    else:
        prim = fala[0]["texto"]
        npal = len(palavras(prim))
        ruim = [p for p in PROIBIDAS if norm(prim).strip().startswith(p)]
        ok = npal <= 45 and not ruim
        motivo = (f"abre com \"{ruim[0]}…\"" if ruim else f"1º parágrafo com {npal} palavras") if not ok else f"{npal} palavras, abre direto"
        item(1, "Gancho curto e direto", ok, motivo,
             "Abra com o que a pessoa ganha ou perde, em até 45 palavras (≈15 s), sem \"Imagine…\", \"Neste vídeo…\", \"Olá\".")
    # 2. telas
    item(2, "Pistas de tela (mín. 3)", len(telas) >= 3, f"{len(telas)} marcações [TELA: …]",
         "Ponha [TELA: o que aparece] onde quem assiste precisa VER algo (manchete, comparação, código).")
    # 3. gráficos com gatilho
    if not graficos:
        item(3, "Gráficos com palavra-gatilho", False, "nenhum [GRÁFICO n: \"frase\"]",
             "Escolha até 4 momentos e marque a frase exata da fala em que o gráfico se revela.")
    else:
        probs = []
        for g in graficos:
            pos = achar(g["gatilho"], fp)
            g["posicoes"] = pos
            if not pos:
                probs.append(f"gráfico {g['n']}: \"{g['gatilho']}\" não está na fala")
            elif len(pos) > 1:
                probs.append(f"gráfico {g['n']}: \"{g['gatilho']}\" aparece {len(pos)}x (ambíguo)")
        if len(graficos) > 4:
            probs.append(f"{len(graficos)} gráficos (máx. 4)")
        item(3, "Gráficos com palavra-gatilho", not probs, "; ".join(probs) or f"{len(graficos)} gráfico(s), gatilhos únicos",
             "Copie o gatilho LITERAL da fala e escolha um trecho que aparece uma vez só (aumente o trecho se repetir).")
    # 4. broll
    item(4, "Buracos para B-roll", len(brolls) >= 1, f"{len(brolls)} marcações [BROLL: …]",
         "Entre os gráficos, marque [BROLL: o que deveria aparecer] para buscar um clipe de ~6 s.")
    # 5. duração
    ok = min_min <= minutos <= max_min
    item(5, f"Duração entre {min_min:g} e {max_min:g} min", ok, f"≈ {minutos:.1f} min ({len(fp)} palavras a {PALAVRAS_POR_MIN}/min)",
         "Corte ou acrescente fala; o tamanho certo é o que o assunto pede, dentro da faixa do seu canal.")
    # 6. resultado em branco
    item(6, "Espaço para o resultado filmado", len(resultados) >= 1, f"{len(resultados)} marcações [RESULTADO: …]",
         "Não invente resultado: deixe [RESULTADO: …] em branco e preencha depois de filmar o teste.")
    # 7. fecho com pergunta
    ultima = fala[-1]["texto"] if fala else ""
    item(7, "Fecho com pergunta de verdade", "?" in ultima, "última fala " + ("termina em pergunta" if "?" in ultima else "sem pergunta"),
         "Feche com uma pergunta que a pessoa responde com a experiência dela (nada de \"comenta X\").")

    nota = sum(i["ok"] for i in itens)
    tempos = []
    for g in graficos:
        if g.get("posicoes"):
            seg = g["posicoes"][0] * 60 / PALAVRAS_POR_MIN
            tempos.append({"grafico": g["n"], "gatilho": g["gatilho"], "segundo_estimado": round(seg, 1)})
    return {"nota": nota, "max": len(itens), "itens": itens, "minutos": round(minutos, 2), "tempos": tempos}


def mmss(s):
    return f"{int(s // 60):02d}:{int(s % 60):02d}"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("roteiro")
    ap.add_argument("--tempos", action="store_true", help="mostra quando cada gráfico revela (estimado a 150 palavras/min)")
    ap.add_argument("--min", type=float, default=2.0)
    ap.add_argument("--max", type=float, default=15.0)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    with open(a.roteiro, encoding="utf-8") as f:
        r = checar(f.read(), a.min, a.max)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        for i in r["itens"]:
            print(f"{'✔' if i['ok'] else '✘'} {i['n']}. {i['nome']} — {i['motivo']}")
            if not i["ok"]:
                print(f"   → como corrigir: {i['corrigir']}")
        if a.tempos and r["tempos"]:
            print("\nQuando cada gráfico revela (estimado; para o tempo real use tempos.py com a legenda da narração):")
            for t in r["tempos"]:
                print(f"  gráfico {t['grafico']}: ~{mmss(t['segundo_estimado'])}  ← \"{t['gatilho']}\"")
        veredito = "pronto para gravar" if r["nota"] >= 6 else "ainda não: corrija os ✘"
        print(f"Nota: {r['nota']}/{r['max']} — {veredito}")
    return 0 if r["nota"] >= 6 else 1


if __name__ == "__main__":
    sys.exit(main())
