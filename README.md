# Do assunto ao vídeo com o Google Antigravity 2.0

[![Do assunto ao vídeo com o Antigravity](guia/assets/banner.jpg)](https://inematds.github.io/video-com-antigravity/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Google Antigravity 2.0 é o app de agentes do Google, e tem uma tela para quem não programa (o layout Knowledge Work). Com ele dá
para fazer um episódio do YouTube em 5 etapas: achar o assunto, escrever o roteiro, criar os gráficos animados, buscar os
clipes de apoio (B-roll) e montar o MP4 em 1080p. Este kit traz os 5 prompts em português, os modelos do roteiro e do placar,
e 4 conferidores que rodam no seu computador e pegam os erros mais comuns antes de você gastar cota. Precisa só de Python 3.

> **Importante:** este kit **não testou o Antigravity**: ele não está instalado na máquina onde o kit foi feito. O que o app faz
> vem da [documentação oficial](https://antigravity.google/docs). As "saídas reais" deste repositório são dos nossos 4 scripts.
> **Plano:** o Gemini 4 Hydrogen está em todos os planos, inclusive o grátis. O Neon, o Orchestrator e o `/swarm` são dos planos
> Google AI Pro e Ultra. Cada prompt diz como fazer no grátis. Tabela completa em [`CUIDADOS.md`](CUIDADOS.md).

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/video-com-antigravity/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=FGEhgBlD1Hk (para quem está começando)
🎬 Vídeo: https://www.youtube.com/watch?v=5CxE1HL8L00 (o que a demonstração mostrou)

🛠️ Construir do zero (playbook): [`PLAYBOOK.md`](PLAYBOOK.md), da pasta vazia ao kit conferido, com os comandos, os prompts e os testes.

## Quanto custa

O guia e o kit são grátis, e o plano grátis do Google Antigravity já faz as 5 etapas, com limite de uso que renova por semana. Os recursos avançados pedem Google AI Pro ou Ultra: confira o preço no site oficial. O kit não chama API nem cobra por uso.

- **🧠 IA:** No Antigravity, a IA pesquisa, escreve o roteiro, cria os gráficos, busca clipes e monta o vídeo. Tudo isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Os 4 conferidores rodam no seu computador só com Python 3. Não chamam IA nem internet. Se uma IA rodar e explicar o resultado, ela gasta o limite do plano dela.

## O que vem no kit

Este kit serve para você levar um assunto da semana até o vídeo pronto no Google Antigravity, com pedidos prontos e conferidores que pegam os erros mais comuns. Para isso, você recebe:

**As peças principais**

- **[Cinco etapas de pedidos prontos](prompts/)**: trazem os textos para colar no Antigravity: pesquisa, roteiro, gráficos, clipes de apoio e edição.
- **[Conferidor de audiência](ritmo.py)**: calcula as visualizações por hora e compara cada vídeo com o normal do próprio canal.
- **[Conferidor de roteiro](checar_roteiro.py)**: dá nota de 0 a 7 para itens como gancho, marcas de tela, duração e pergunta final, e diz como corrigir.
- **[Conferidor de clipes](checar_broll.py)**: barra na sua lista o clipe sem autorização de reúso anotada, sem conferência ou com duração fora de 3 a 10 segundos.
- **[Conferidor do tempo dos gráficos](tempos.py)**: lê a legenda da narração e mostra em que segundo cada gráfico deve aparecer.
- **[Modelos para preencher](modelos/)**: dão o formato do roteiro, do placar do teste, da pesquisa de vídeos e da lista de clipes.

**O que vem junto**

- **[Exemplo de episódio](exemplos/)**: mostra roteiro, planilhas e legenda fictícios, com a resposta de cada conferidor.
- **[Folha de cuidados](CUIDADOS.md)**: explica o que roda no plano grátis e no pago, quando um clipe pode ser usado e por que não inventar resultado.
- **[Manual para montar o kit](PLAYBOOK.md)**: ensina a refazer o kit a partir de uma pasta vazia, com comandos e conferência dos passos.
- **[Testes dos conferidores](tests/test_kit.py)**: verificam com 22 testes automáticos se os quatro conferidores respondem como deveriam.

## O processo, do início ao fim

Quem faz: 🧠 você · ⚙️ script deste kit · 🤖 o agente no Antigravity

| # | Passo | Comando / arquivo | Quem |
|---|---|---|---|
| 1 | Pedir 3 assuntos da semana com tração, com links e views | `/browser …` ([`prompts/01-pesquisa.md`](prompts/01-pesquisa.md)) | 🤖 |
| 2 | Conferir se o vídeo campeão bomba mesmo ou é só canal grande (views por hora × mediana do canal) | `python3 ritmo.py pesquisa.csv --alvo "título"` | ⚙️ |
| 3 | Escolher a pergunta que dá para testar na tela | prompt 3 da etapa 1 | 🧠 + 🤖 |
| 4 | Estudar como 3 bons canais contam a história e salvar como skill de roteiro | `/swarm …` ([`prompts/02-roteiro.md`](prompts/02-roteiro.md)) | 🤖 |
| 5 | Escrever o episódio com `[TELA]`, `[BROLL]` e `[RESULTADO]` em branco | modelo [`modelos/episodio.md`](modelos/episodio.md) | 🤖 |
| 6 | Conferir o roteiro: gancho, telas, gatilhos, B-roll, duração, resultado em branco, pergunta no fecho (nota 0–7) | `python3 checar_roteiro.py episodio.md --tempos` | ⚙️ |
| 7 | Marcar 4 gráficos com a palavra-gatilho e gerar as animações 16:9 | [`prompts/03-graficos.md`](prompts/03-graficos.md) | 🤖 |
| 8 | Buscar um clipe de ~6 s para cada buraco, com outro agente conferindo o tempo | `/swarm …` ([`prompts/04-broll.md`](prompts/04-broll.md)) | 🤖 |
| 9 | Conferir os clipes: link, duração, **autorização de reúso**, conferido | `python3 checar_broll.py broll.csv --roteiro episodio.md` | ⚙️ |
| 10 | Filmar o teste e preencher o placar | [`modelos/placar.md`](modelos/placar.md) | 🧠 |
| 11 | Gerar a narração, montar e pedir a prévia | [`prompts/05-edicao.md`](prompts/05-edicao.md) | 🤖 |
| 12 | Conferir o segundo exato de cada gatilho na narração (cedo/tarde) | `python3 tempos.py episodio.md narracao.srt --previsto 1=12` | ⚙️ |
| 13 | Assistir à abertura com som, ajustar e exportar o MP4 1080p aprovado | "Segure essa revelação até eu dizer…" | 🧠 + 🤖 |

## O que tem aqui

| Arquivo | Para quê |
|---|---|
| `prompts/01…05` | Os 5 prompts em PT, um por etapa, com o plano que cada um pede e a alternativa no grátis |
| `ritmo.py` | Views por hora e quantas vezes isso é a mediana do canal (1,5x ou mais = acima do normal) |
| `checar_roteiro.py` | 7 itens, nota 0–7; `--tempos` estima quando cada gráfico revela; sai com 0 se a nota for ≥ 6 |
| `checar_broll.py` | Barra clipe sem autorização de reúso, sem conferência, fora de 3–10 s; `--roteiro` põe na ordem |
| `tempos.py` | Lê a legenda da narração e diz o segundo de cada palavra-gatilho; `--previsto` diz se está cedo ou tarde |
| `modelos/` | `episodio.md`, `placar.md`, `pesquisa.csv`, `broll.csv` |
| `exemplos/` | Episódio de exemplo (nota 7/7, resultados em branco), CSVs e legenda de exemplo, `saidas.txt` |
| `CUIDADOS.md` | O que roda no grátis, reúso de clipes, resultado que não se inventa, cota |
| `tests/` | 22 testes: `python3 -m unittest discover -s tests -t .` |

Saída real (do `ritmo.py`, com o CSV de exemplo):

```text
Alvo: Notícia A: IA lê conta de luz (exemplo)
  302.000 views em 23 h = 13.130 views por hora
  Mediana dos outros vídeos do canal: 8.000 views por hora
  Leitura: 1.6x — ACIMA do normal do canal
```

No mesmo CSV, o vídeo do canal pequeno faz só 1.750 views por hora, mas isso é **12,8x** o normal dele: o assunto pegou ali.
Todas as saídas: [`exemplos/saidas.txt`](exemplos/saidas.txt).

## Manutenção

```bash
python3 -m unittest discover -s tests -t .
# depois de mudar um script ou exemplo, regenere exemplos/saidas.txt com os 4 comandos que estão no topo de cada bloco dele
```

## Fontes

- Documentação oficial do Google Antigravity: [modelos e Orchestrator](https://antigravity.google/docs/models),
  [planos](https://antigravity.google/docs/plans), [`/browser`](https://antigravity.google/docs/commands/browser),
  [`/swarm`](https://antigravity.google/docs/swarm), [primeiros passos](https://antigravity.google/docs/getting-started).
- Fluxo de 5 etapas inspirado numa demonstração pública em vídeo (dezembro de 2026); prompts reescritos em português pelo INEMA.

## Licença

MIT. Kit grátis do [INEMA.CLUB](https://inema.club).
