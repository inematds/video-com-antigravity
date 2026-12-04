import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

import checar_broll  # noqa: E402
import checar_roteiro  # noqa: E402
import ritmo  # noqa: E402
import tempos  # noqa: E402

EX = os.path.join(RAIZ, "exemplos")


def rodar(fn, args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = fn(args)
    return rc, buf.getvalue()


def tmp(conteudo, sufixo):
    f = tempfile.NamedTemporaryFile("w", suffix=sufixo, delete=False, encoding="utf-8")
    f.write(conteudo)
    f.close()
    return f.name


class Ritmo(unittest.TestCase):
    def test_numeros(self):
        self.assertEqual(ritmo.views_num("302.000"), 302000)
        self.assertEqual(ritmo.views_num("302,000"), 302000)
        self.assertEqual(ritmo.views_num("302k"), 302000)
        self.assertEqual(ritmo.views_num("1,2M"), 1200000)
        self.assertEqual(ritmo.views_num("21 mil"), 21000)
        self.assertEqual(ritmo.horas_num("22,5"), 22.5)

    def test_exemplo_acima_do_normal(self):
        rc, out = rodar(ritmo.main, [os.path.join(EX, "pesquisa-exemplo.csv"), "--alvo", "Notícia A:"])
        self.assertEqual(rc, 0)
        self.assertIn("13.130 views por hora", out)
        self.assertIn("1.6x — ACIMA do normal do canal", out)

    def test_canal_pequeno_vence_em_vezes(self):
        linhas, _ = ritmo.ler(os.path.join(EX, "pesquisa-exemplo.csv"))
        ritmo.analisar(linhas)
        maior = max(linhas, key=lambda v: v["vezes"])
        self.assertEqual(maior["canal"], "Canal Pequeno")

    def test_sem_base(self):
        p = tmp("titulo,canal,views,horas\nSó um,Canal X,1000,10\n", ".csv")
        rc, out = rodar(ritmo.main, [p, "--alvo", "Só"])
        self.assertEqual(rc, 0)
        self.assertIn("sem base", out)

    def test_horas_zero_e_coluna_faltando(self):
        p = tmp("titulo,canal,views,horas\nA,C,100,0\n", ".csv")
        self.assertEqual(rodar(ritmo.main, [p])[0], 1)
        p = tmp("titulo,canal,views\nA,C,100\n", ".csv")
        rc, out = rodar(ritmo.main, [p])
        self.assertEqual(rc, 1)
        self.assertIn("horas", out)

    def test_alvo_inexistente(self):
        rc, _ = rodar(ritmo.main, [os.path.join(EX, "pesquisa-exemplo.csv"), "--alvo", "não existe"])
        self.assertEqual(rc, 1)


class Roteiro(unittest.TestCase):
    def test_exemplo_7_de_7(self):
        with open(os.path.join(EX, "episodio-exemplo.md"), encoding="utf-8") as f:
            r = checar_roteiro.checar(f.read())
        self.assertEqual(r["nota"], 7, [i for i in r["itens"] if not i["ok"]])
        self.assertEqual([t["grafico"] for t in r["tempos"]], [1, 2, 3, 4])

    def test_modelo_vazio_reprova(self):
        rc, out = rodar(checar_roteiro.main, [os.path.join(RAIZ, "modelos", "episodio.md")])
        self.assertEqual(rc, 1)
        self.assertIn("não está na fala", out)

    def test_abertura_proibida(self):
        r = checar_roteiro.checar("Imagine que a IA lê sua conta.\n\nE aí?\n")
        self.assertFalse(r["itens"][0]["ok"])
        self.assertIn("imagine", r["itens"][0]["motivo"])

    def test_gatilho_ambiguo_e_acentos(self):
        txt = 'A conta veio alta.\n\n[GRÁFICO 1: "conta"]\n\nA conta de novo?\n'
        r = checar_roteiro.checar(txt)
        self.assertIn("2x", r["itens"][2]["motivo"])
        txt = '[GRAFICO 1: "Cobrança Duplicada"]\n\nachamos a cobranca duplicada?\n'
        r = checar_roteiro.checar(txt)
        self.assertTrue(r["itens"][2]["ok"], r["itens"][2]["motivo"])

    def test_mais_de_4_graficos(self):
        fala = "um dois tres quatro cinco seis"
        gs = "\n".join(f'[GRÁFICO {i}: "{p}"]' for i, p in enumerate(fala.split(), 1))
        r = checar_roteiro.checar(gs + "\n" + fala + "?\n")
        self.assertFalse(r["itens"][2]["ok"])
        self.assertIn("máx. 4", r["itens"][2]["motivo"])

    def test_marcacoes_nao_contam_como_fala(self):
        fala, telas, graficos, brolls, res = checar_roteiro.ler(
            "# Título\n> nota\nFala.\n[TELA: x]\n[BROLL: y]\n[RESULTADO: z]\n")
        self.assertEqual([f["texto"] for f in fala], ["Fala."])
        self.assertEqual((len(telas), len(brolls), len(res)), (1, 1, 1))

    def test_fecho_sem_pergunta(self):
        r = checar_roteiro.checar("Gancho curto.\n\nFim do vídeo.\n")
        self.assertFalse(r["itens"][6]["ok"])


class Broll(unittest.TestCase):
    def test_exemplo_1_de_3(self):
        rc, out = rodar(checar_broll.main, [os.path.join(EX, "broll-exemplo.csv"),
                                            "--roteiro", os.path.join(EX, "episodio-exemplo.md")])
        self.assertEqual(rc, 1)
        self.assertIn("Clipes ok: 1/3", out)
        self.assertIn("sem autorização de reúso", out)
        self.assertIn("duração 16 s", out)
        self.assertIn("não conferido", out)

    def test_tempos(self):
        self.assertEqual(checar_broll.segundos("1:05"), 65)
        self.assertEqual(checar_broll.segundos("01:00:02"), 3602)
        self.assertEqual(checar_broll.segundos("65,5"), 65.5)
        with self.assertRaises(ValueError):
            checar_broll.segundos("")

    def test_linha_boa(self):
        row = {"trecho": "x", "link": "https://youtu.be/abcdefghijk", "inicio": "0:10", "fim": "0:16",
               "reuso": "CC BY", "conferido": "Sim"}
        dur, erros, avisos = checar_broll.checar_linha(row)
        self.assertEqual((dur, erros, avisos), (6, [], []))

    def test_link_e_fim_antes(self):
        row = {"trecho": "x", "link": "https://vimeo.com/1", "inicio": "0:20", "fim": "0:10",
               "reuso": "CC BY", "conferido": "sim"}
        _, erros, _ = checar_broll.checar_linha(row)
        self.assertIn("link não é de vídeo do YouTube", erros)
        self.assertIn("fim antes do início", erros)

    def test_reuso_nao_sei(self):
        for v in ("", "não", "Não sei", "?"):
            row = {"trecho": "x", "link": "https://youtu.be/abcdefghijk", "inicio": "0", "fim": "6",
                   "reuso": v, "conferido": "sim"}
            self.assertTrue(any("reúso" in e for e in checar_broll.checar_linha(row)[1]), v)

    def test_aviso_fora_do_ideal(self):
        row = {"trecho": "x", "link": "https://youtu.be/abcdefghijk", "inicio": "0", "fim": "9",
               "reuso": "CC BY", "conferido": "sim"}
        _, erros, avisos = checar_broll.checar_linha(row)
        self.assertEqual(erros, [])
        self.assertTrue(avisos)


class Tempos(unittest.TestCase):
    def test_exemplo(self):
        rc, out = rodar(tempos.main, [os.path.join(EX, "episodio-exemplo.md"),
                                      os.path.join(EX, "narracao-exemplo.srt"), "--previsto", "1=40", "2=56", "3=76.6"])
        self.assertEqual(rc, 0)
        self.assertIn("CEDO demais", out)
        self.assertIn("TARDE", out)
        self.assertIn("ok, no tempo certo", out)

    def test_gatilho_nao_falado(self):
        srt = tmp("1\n00:00:00,000 --> 00:00:02,000\noutra coisa\n", ".srt")
        rc, out = rodar(tempos.main, [os.path.join(EX, "episodio-exemplo.md"), srt])
        self.assertEqual(rc, 1)
        self.assertIn("não foi falado", out)

    def test_roteiro_sem_grafico(self):
        md = tmp("Só fala?\n", ".md")
        rc, _ = rodar(tempos.main, [md, os.path.join(EX, "narracao-exemplo.srt")])
        self.assertEqual(rc, 1)


if __name__ == "__main__":
    unittest.main()
