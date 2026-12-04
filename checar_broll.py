#!/usr/bin/env python3
"""checar_broll.py — os clipes de B-roll podem entrar no vídeo?

Lê a lista de clipes (CSV, modelo: modelos/broll.csv) e confere cada linha:
link do YouTube, início antes do fim, duração perto de 6 s, onde o criador
autoriza o reúso, e se alguém ABRIU o link no tempo marcado e viu a cena.

CSV (cabeçalho obrigatório): trecho,link,inicio,fim,reuso,conferido
  trecho    = a frase do roteiro em que o clipe entra
  inicio/fim = 1:05, 01:05, 65 ou 65.5
  reuso     = onde está a autorização: "CC BY (aba Licença)", "descrição: livre para reúso",
              "permissão por e-mail 02/12". Vazio, "não", "?" ou "não sei" = não pode.
  conferido = sim / não (alguém abriu no tempo marcado e a cena é a certa)

Uso:
  python3 checar_broll.py modelos/broll.csv
  python3 checar_broll.py minha-lista.csv --roteiro meu-episodio.md   # + põe na ordem do roteiro
Sai com 0 se TODAS as linhas passarem.
"""
import argparse
import csv
import re
import sys
import unicodedata

DUR_MIN, DUR_MAX = 3.0, 10.0      # fora disso: erro
IDEAL_MIN, IDEAL_MAX = 4.0, 8.0   # fora disso: aviso
LINK = re.compile(r"^https?://(www\.|m\.)?(youtube\.com/(watch\?v=|shorts/)|youtu\.be/)[\w-]{6,}")
NAO = {"", "nao", "não", "?", "nao sei", "não sei", "sem", "nenhum", "-"}


def segundos(t):
    t = str(t).strip().replace(",", ".")
    if not t:
        raise ValueError("tempo vazio")
    partes = t.split(":")
    if len(partes) > 3:
        raise ValueError(f"tempo inválido: {t}")
    s = 0.0
    for p in partes:
        s = s * 60 + float(p)
    return s


def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    return " ".join("".join(c for c in t if unicodedata.category(c) != "Mn").split())


def checar_linha(row):
    erros, avisos = [], []
    link = (row.get("link") or "").strip()
    if not LINK.match(link):
        erros.append("link não é de vídeo do YouTube")
    try:
        ini, fim = segundos(row.get("inicio", "")), segundos(row.get("fim", ""))
        dur = fim - ini
        if dur <= 0:
            erros.append("fim antes do início")
        elif dur < DUR_MIN or dur > DUR_MAX:
            erros.append(f"duração {dur:g} s (use entre {DUR_MIN:g} e {DUR_MAX:g} s)")
        elif dur < IDEAL_MIN or dur > IDEAL_MAX:
            avisos.append(f"duração {dur:g} s (o ideal é ~6 s)")
    except ValueError as e:
        dur = None
        erros.append(str(e))
    if norm(row.get("reuso") or "") in NAO:
        erros.append("sem autorização de reúso: ache onde o criador permite (licença CC BY, descrição) ou troque o clipe")
    if norm(row.get("conferido") or "") not in ("sim", "s", "yes", "ok"):
        erros.append("não conferido: abra o link no início marcado e veja se a cena é a certa")
    if not (row.get("trecho") or "").strip():
        erros.append("falta o trecho do roteiro em que o clipe entra")
    return dur, erros, avisos


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--roteiro", help="roteiro .md para ordenar os clipes pela posição do trecho")
    a = ap.parse_args(argv)
    with open(a.csv, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        faltam = {"trecho", "link", "inicio", "fim", "reuso", "conferido"} - set(r.fieldnames or [])
        if faltam:
            print(f"✘ faltam colunas no cabeçalho: {', '.join(sorted(faltam))}")
            return 1
        linhas = list(enumerate(r, start=2))
    texto = ""
    if a.roteiro:
        with open(a.roteiro, encoding="utf-8") as f:
            texto = norm(f.read())
    resultado = []
    for n, row in linhas:
        dur, erros, avisos = checar_linha(row)
        pos = texto.find(norm(row.get("trecho") or "")) if texto else n
        if texto and pos < 0:
            avisos.append("trecho não encontrado no roteiro (vai para o fim da lista)")
            pos = 10 ** 9
        resultado.append((pos, n, row, dur, erros, avisos))
    if texto:
        resultado.sort()
    ok = 0
    for i, (_, n, row, dur, erros, avisos) in enumerate(resultado, 1):
        marca = "✘" if erros else "✔"
        ok += not erros
        d = f"{dur:g} s" if dur and dur > 0 else "—"
        print(f"{marca} {i}. (linha {n}) {d:>6}  \"{(row.get('trecho') or '').strip()[:55]}\"")
        for e in erros:
            print(f"     ✘ {e}")
        for w in avisos:
            print(f"     ! {w}")
    total = len(resultado)
    print(f"Clipes ok: {ok}/{total}" + (" — pode montar" if ok == total and total else " — corrija os ✘ antes de montar"))
    return 0 if total and ok == total else 1


if __name__ == "__main__":
    sys.exit(main())
