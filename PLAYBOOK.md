# Playbook — montar o kit "do assunto ao vídeo" a partir de uma pasta vazia

Este é o manual de construção do kit. O [README](README.md) mostra como usar o kit pronto; aqui você monta o kit do
zero, arquivo por arquivo, e confere cada passo. O [guia](https://inematds.github.io/video-com-antigravity/guia/)
explica a ideia sem comando nenhum.

## 1. O que você vai construir

Uma pasta com os 5 pedidos (prompts) para o Google Antigravity 2.0 e 4 conferidores em Python. Os conferidores pegam os
erros mais comuns de cada etapa antes de você gastar cota no app.

O resultado final: uma pasta `meu-kit/` no seu computador. Ela não roda sozinha nem fica no ar. Você usa a cada
episódio: o agente faz a etapa no Antigravity, e você roda o conferidor daquela etapa na pasta.

```text
 Antigravity (o agente faz)            Seu computador (o kit confere)
 ─────────────────────────             ──────────────────────────────
 1. Pesquisa  → pesquisa.csv    ──▶    ritmo.py          views/h × normal do canal
 2. Roteiro   → episodio.md     ──▶    checar_roteiro.py nota 0–7
 3. Gráficos  (gatilhos no roteiro)
 4. B-roll    → broll.csv       ──▶    checar_broll.py   autorização, duração, conferido
 5. Narração  → narracao.srt    ──▶    tempos.py         segundo exato de cada gráfico
                                        ↓
                         você corrige e pede a próxima etapa
```

**Termos:**

- **Prompt:** o pedido que você cola no app.
- **Cota:** quanto você pode usar o app antes de ter de esperar. No grátis, ela renova por semana.
- **Hydrogen, Neon, Carbon** (nomes completos: Gemini 4 Hydrogen etc.)**:** os modelos de IA do Antigravity. O Hydrogen é o rápido e vem em todos os planos; Neon e
  Carbon são os maiores, dos planos pagos.
- **Orchestrator:** modo pago em que o Neon planeja e o Hydrogen executa.
- **`/browser` e `/swarm`:** comandos do app. O `/browser` abre páginas por você, e vem no grátis. O `/swarm` põe vários
  agentes trabalhando ao mesmo tempo, e é pago.
- **CC BY:** licença Creative Commons que deixa reusar o clipe, desde que você dê o crédito ao criador.
- **B-roll:** clipe curto de apoio, de uns 6 s, que cobre a fala.
- **Palavra-gatilho:** a frase da narração em que um gráfico deve aparecer.
- **Mediana:** o valor do meio de uma lista em ordem. Um vídeo que viralizou não puxa a mediana para cima, como puxaria a
  média.
- **CSV:** planilha em texto, com uma linha por item e as colunas separadas por vírgula.
- **SRT:** arquivo de legenda com o tempo de cada fala.
- **Código de saída:** o número que um programa devolve ao terminar. `0` = passou, `1` = tem erro. Você vê com
  `echo $?` logo depois do comando.
- **Skill:** uma instrução guardada no app para o agente reusar depois (o prompt da etapa 2 cria uma de roteiro).
- **Teste:** um programa que confere outro. `python3 -m unittest` roda os testes da pasta `tests/`.
- **Quem faz:** 🧠 você · ⚙️ um programa · 🤖 um agente de IA (Claude Code, Codex ou o Antigravity).

## 2. Antes de começar

| Precisa | Versão | Para quê |
|---|---|---|
| Python 3 | recente (testado no 3.12, Linux) | rodar os 4 conferidores; só biblioteca padrão, nada de `pip install` |
| Um terminal bash com `curl` | Linux e Mac já têm; no Windows, o **Git Bash** (vem com o Git for Windows) ou o WSL | todos os comandos deste playbook |
| git | qualquer | opcional, para versionar a pasta |
| Google Antigravity 2.0 | app do Google | as 5 etapas; no grátis só o modelo Hydrogen (ver `CUIDADOS.md`) |
| Claude Code ou Codex | opcional | só se quiser que o agente escreva os scripts por você (passos 4 a 7) |
| Um transcritor que salve `.srt` | qualquer (por exemplo, o Whisper, grátis, roda no computador) | só na etapa 5 de um episódio de verdade |

**Custo:**

- O kit é grátis, com licença MIT, e os conferidores não chamam API nenhuma.
- O Antigravity é grátis com o modelo Hydrogen, e a cota renova por semana.
- Neon, Orchestrator e `/swarm` são dos planos Google AI Pro e Ultra (documentação oficial, conferida em 04/12/2026).

**Aviso:** o kit não testou o Antigravity, porque ele não está instalado na máquina onde o kit foi feito. O que o app faz
vem da [documentação oficial](https://antigravity.google/docs).

No Windows, rode tudo no Git Bash. Se lá o `python3` não existir, use `python` no lugar dele.

## 3. A árvore final

```text
meu-kit/
├── ritmo.py               # etapa 1: views por hora × mediana do canal
├── checar_roteiro.py      # etapa 2: 7 itens, nota 0–7 (e a base que o tempos.py importa)
├── checar_broll.py        # etapa 4: link, duração 3–10 s, autorização de reúso, conferido
├── tempos.py              # etapa 5: segundo exato de cada palavra-gatilho na legenda
├── prompts/
│   ├── 01-pesquisa.md     # os pedidos para colar no Antigravity, um arquivo por etapa
│   ├── 02-roteiro.md
│   ├── 03-graficos.md
│   ├── 04-broll.md
│   └── 05-edicao.md
├── modelos/
│   ├── episodio.md        # roteiro em branco com as marcações
│   ├── placar.md          # placar do teste, preenchido depois de filmar
│   ├── pesquisa.csv       # cabeçalho da pesquisa
│   └── broll.csv          # cabeçalho da lista de clipes
├── exemplos/              # um episódio inteiro de exemplo, para testar os scripts
│   ├── pesquisa-exemplo.csv
│   ├── episodio-exemplo.md
│   ├── broll-exemplo.csv
│   ├── narracao-exemplo.srt
│   └── saidas.txt         # a saída real dos 4 comandos
├── tests/
│   ├── __init__.py
│   └── test_kit.py        # 22 testes: a especificação exata dos 4 scripts
└── CUIDADOS.md            # plano grátis × pago, reúso de clipe, resultado que não se inventa
```

Os scripts têm de 90 a 170 linhas cada e estão no repositório. Nos passos 4 a 7 há dois caminhos:

- **Baixar:** o comando `baixar` traz o script pronto do repositório.
- **Construir:** o prompt pede ao Claude Code ou ao Codex que escreva o script. Os testes e a saída de exemplo já estão
  na pasta (passo 3), e o prompt manda o agente trabalhar até os testes daquele script passarem e a saída ficar igual à
  de `exemplos/saidas.txt`. São eles que dizem os nomes das funções e o texto exato de cada linha.

## 4. Passos

### Passo 1 — a pasta e o atalho de download

**Objetivo:** criar a pasta vazia e um atalho para baixar arquivos do repositório. **Quem:** 🧠 você.

```bash
mkdir -p meu-kit/prompts meu-kit/modelos meu-kit/exemplos meu-kit/tests && cd meu-kit
git init -q   # opcional: sem git, ignore o erro desta linha
RAW=https://raw.githubusercontent.com/inematds/video-com-antigravity/main
baixar() { curl -fsSL "$RAW/$1" -o "$1"; }
```

O atalho `baixar` vale só para esta janela do terminal. Se fechar e abrir outra, entre de novo na pasta `meu-kit` e
repita as duas últimas linhas.

**Conferência:**

```bash
python3 --version          # → Python 3. seguido da versão
baixar LICENSE && head -1 LICENSE   # → MIT License (a licença do kit; serve aqui para testar o atalho)
```

### Passo 2 — os modelos (o que o agente preenche)

**Objetivo:** ter os formatos que o agente do Antigravity deve devolver. **Quem:** 🧠 você.

```bash
for f in pesquisa.csv broll.csv episodio.md placar.md; do baixar modelos/$f; done
```

O que tem em cada um:

- `modelos/pesquisa.csv`: o cabeçalho `titulo,canal,views,horas` e duas linhas de exemplo entre `< >`.
- `modelos/broll.csv`: o cabeçalho `trecho,link,inicio,fim,reuso,conferido` e uma linha entre `< >`.
- `modelos/episodio.md`: o roteiro em branco, com as seções Abertura, A notícia, O teste e O que você leva.
- `modelos/placar.md`: a tabela do teste, que você preenche depois de filmar: uma linha por pergunta (achou o
  problema? explicou claro? inventou algo?) e uma coluna por candidato.

O que importa no roteiro são 4 marcações, cada uma numa linha própria. O resto do texto é a fala:

```text
[TELA: o que aparece]
[GRÁFICO 1: "frase exata da fala"]
[BROLL: o que cobrir]
[RESULTADO: em branco até filmar]
```

Os modelos são para copiar, não para rodar: passados direto a um conferidor, eles dão erro (ver seção 6).

**Conferência:** `ls modelos` → `broll.csv  episodio.md  pesquisa.csv  placar.md`.

### Passo 3 — os exemplos e os testes

**Objetivo:** ter um episódio fictício completo e os 22 testes, para conferir os scripts sem o Antigravity. **Quem:** 🧠 você.

```bash
for f in pesquisa-exemplo.csv episodio-exemplo.md broll-exemplo.csv narracao-exemplo.srt saidas.txt; do baixar exemplos/$f; done
touch tests/__init__.py; baixar tests/test_kit.py
```

O `pesquisa-exemplo.csv` tem dois canais, de propósito. O vídeo do canal grande parece enorme e o do canal pequeno parece
pouco, mas no canal pequeno o assunto pegou mais. O `broll-exemplo.csv` tem 3 clipes, e só 1 passa. O `saidas.txt` tem
a saída certa dos 4 comandos, um bloco por comando, cada um começando com `$`.

Crie também os 4 scripts vazios, nos dois caminhos. Os testes abrem os 4 scripts de uma vez; com os arquivos vazios no
lugar, o teste de um script já roda antes de os outros existirem. O `baixar` e o agente escrevem por cima deles depois.

```bash
touch ritmo.py checar_roteiro.py checar_broll.py tempos.py
```

**Conferência:** `ls exemplos tests` → os 5 exemplos, `__init__.py` e `test_kit.py`.

### Passo 4 — `ritmo.py`: grande mesmo, ou só canal grande?

**Objetivo:** dividir as views pelas horas no ar e comparar com a mediana dos outros vídeos do mesmo canal. **Quem:** 🤖 ou 🧠.

**Baixar:** `baixar ritmo.py`. **Construir:** abra o Claude Code ou o Codex dentro da pasta `meu-kit` e cole:

```text
Escreva ritmo.py em Python 3, só biblioteca padrão, com textos em português.
Entrada: um CSV com cabeçalho titulo,canal,views,horas. views aceita 302000, 302.000, 302k, 302 mil e 1,2M;
horas aceita 22.5 e 22,5 e tem de ser maior que zero.
Para cada vídeo: views por hora; mediana das views por hora dos OUTROS vídeos do mesmo canal; vezes = a razão.
Leitura: >= 1.5 "ACIMA do normal do canal", <= 0.67 "abaixo do normal do canal", senão "normal para o canal".
Opções: --alvo "trecho do título" e --json.
A especificação exata está em tests/test_kit.py (classe Ritmo: nomes das funções, main(argv) que devolve o código de
saída, mensagens) e em exemplos/saidas.txt (o 1º bloco, que começa com "$ python3 ritmo.py").
Trabalhe até: (1) python3 -m unittest tests.test_kit.Ritmo passar, sem mudar o teste; (2) a saída de
python3 ritmo.py exemplos/pesquisa-exemplo.csv --alvo "Notícia A:" ficar igual, linha por linha, a esse bloco.
```

**Conferência:**

```bash
python3 -m unittest tests.test_kit.Ritmo 2>&1 | tail -1     # → OK
python3 ritmo.py exemplos/pesquisa-exemplo.csv --alvo "Notícia A:" | tail -4
```
→
```text
Alvo: Notícia A: IA lê conta de luz (exemplo)
  302.000 views em 23 h = 13.130 views por hora
  Mediana dos outros vídeos do canal: 8.000 views por hora
  Leitura: 1.6x — ACIMA do normal do canal
```

### Passo 5 — `checar_roteiro.py`: o roteiro está pronto para gravar?

**Objetivo:** conferir 7 itens do roteiro e dar nota de 0 a 7. **Quem:** 🤖 ou 🧠. O `tempos.py` e o `checar_broll.py`
usam funções deste arquivo.

**Baixar:** `baixar checar_roteiro.py`. **Construir:**

```text
Escreva checar_roteiro.py em Python 3, só biblioteca padrão, em português. Lê um roteiro Markdown:
texto comum = fala; linhas próprias [TELA: …], [GRÁFICO n: "gatilho"], [BROLL: …], [RESULTADO: …] são marcações;
linhas que começam com #, >, <!-- ou --- não são fala. Exponha ler(texto) -> (fala, telas, graficos, brolls, resultados)
e palavras(texto) = lista de palavras minúsculas, sem acento e sem pontuação (os outros scripts importam as duas).
Os 7 itens, cada um com ✔/✘, o motivo e como corrigir:
1 gancho em até 45 palavras, sem abrir com imagine/neste vídeo/hoje vamos/você sabia/olá/oi pessoal/fala galera/eu fiz;
2 pelo menos 3 [TELA]; 3 de 1 a 4 gráficos, gatilho copiado literal da fala e que aparece uma vez só (sem diferença de acento);
4 pelo menos 1 [BROLL]; 5 duração de 2 a 15 min a 150 palavras por minuto; 6 pelo menos 1 [RESULTADO];
7 a última fala termina em pergunta. Sai 0 se a nota for >= 6, senão 1. Opções: --tempos e --json.
A especificação exata está em tests/test_kit.py (classe Roteiro) e no 2º bloco de exemplos/saidas.txt
("$ python3 checar_roteiro.py …"). Trabalhe até python3 -m unittest tests.test_kit.Roteiro passar, sem mudar o teste,
e a saída de python3 checar_roteiro.py exemplos/episodio-exemplo.md --tempos ficar igual a esse bloco.
```

**Conferência:**

```bash
python3 -m unittest tests.test_kit.Roteiro 2>&1 | tail -1                     # → OK
python3 checar_roteiro.py exemplos/episodio-exemplo.md --tempos | tail -1      # → Nota: 7/7 — pronto para gravar
python3 checar_roteiro.py modelos/episodio.md > /dev/null; echo "saída $?"   # → saída 1 (o modelo em branco tira 5/7)
```

### Passo 6 — `checar_broll.py`: o clipe pode entrar?

**Objetivo:** barrar clipe sem autorização de reúso, fora de 3–10 s ou que ninguém conferiu. **Quem:** 🤖 ou 🧠.

**Baixar:** `baixar checar_broll.py`. **Construir:**

```text
Escreva checar_broll.py em Python 3, só biblioteca padrão, em português. Entrada: CSV com cabeçalho
trecho,link,inicio,fim,reuso,conferido. Para cada linha:
link do YouTube válido (watch?v=, shorts/ ou youtu.be/); inicio e fim aceitam 1:05, 01:05, 1:00:02, 65 ou 65,5, e o fim
vem depois do início; duração entre 3 e 10 s (é erro) e aviso fora de 4–8 s; reuso vazio, "não", "?", "não sei", "sem",
"nenhum" ou "-" = sem autorização; conferido diferente de sim = não conferido.
Fim: "Clipes ok: X/Y". Sai 0 só se todas passarem. --roteiro episodio.md põe os clipes na ordem em que o trecho aparece
no roteiro (importe palavras de checar_roteiro).
A especificação exata está em tests/test_kit.py (classe Broll) e no 3º bloco de exemplos/saidas.txt
("$ python3 checar_broll.py …"). Trabalhe até python3 -m unittest tests.test_kit.Broll passar, sem mudar o teste,
e a saída do comando desse bloco ficar igual a ele.
```

**Conferência:**

```bash
python3 -m unittest tests.test_kit.Broll 2>&1 | tail -1     # → OK
python3 checar_broll.py exemplos/broll-exemplo.csv --roteiro exemplos/episodio-exemplo.md | tail -1
```
→ `Clipes ok: 1/3 — corrija os ✘ antes de montar`

### Passo 7 — `tempos.py`: o segundo exato de cada gráfico

**Objetivo:** ler a legenda da narração e dizer quando cada palavra-gatilho é falada. Com `--previsto`, diz se o
gráfico entra cedo ou tarde. **Quem:** 🤖 ou 🧠.

**Baixar:** `baixar tempos.py`. **Construir:**

```text
Escreva tempos.py em Python 3, só biblioteca padrão, em português. Uso: tempos.py roteiro.md narracao.srt [--previsto 1=40 2=56].
Importe ler e palavras de checar_roteiro.py. Leia o SRT; dentro de cada bloco, reparta o tempo igualmente entre as palavras.
Para cada [GRÁFICO n: "gatilho"], ache a sequência de palavras do gatilho na legenda e diga o segundo da 1ª vez.
Com --previsto (tolerância de 0,3 s), diga se hoje o gráfico revela CEDO ou TARDE e para qual tempo mover.
Gatilho que não foi falado ou roteiro sem gráfico: sai 1.
A especificação exata está em tests/test_kit.py (classe Tempos) e no 4º bloco de exemplos/saidas.txt
("$ python3 tempos.py …"). Trabalhe até python3 -m unittest tests.test_kit.Tempos passar, sem mudar o teste,
e a saída do comando desse bloco ficar igual a ele.
```

**Conferência:**

```bash
python3 -m unittest tests.test_kit.Tempos 2>&1 | tail -1     # → OK
python3 tempos.py exemplos/episodio-exemplo.md exemplos/narracao-exemplo.srt --previsto 1=40 2=56 | head -2
```
→
```text
✔ gráfico 1: revela em 00:40.400  ← "vira dinheiro no fim do ano"
     ! hoje revela 0.4 s CEDO demais: segure até 00:40.400
```

### Passo 8 — os 22 testes juntos

**Objetivo:** conferir os 4 scripts de uma vez. Se você (ou o agente) mexer num deles depois e algo quebrar, os testes
mostram. **Quem:** ⚙️.

```bash
python3 -m unittest discover -s tests -t . 2>&1 | tail -3   # roda os testes da pasta tests/ a partir da raiz do kit
python3 ritmo.py exemplos/pesquisa-exemplo.csv --alvo "Notícia A:" | diff - <(sed -n '2,15p' exemplos/saidas.txt) && echo igual
```

As linhas 2 a 15 do `saidas.txt` são o 1º bloco (o do `ritmo.py`); os outros começam nas linhas 17, 33 e 42.

**Conferência:** `Ran 22 tests` … `OK`, e depois `igual` (a saída do `ritmo.py` é idêntica à do repositório). Se um teste
falhar, cole a falha para o agente: "corrija o script, não o teste".

### Passo 9 — os 5 pedidos e os cuidados

**Objetivo:** ter os textos que você cola no Antigravity, cada um com o caminho no plano grátis. **Quem:** 🧠.

```bash
for n in 01-pesquisa 02-roteiro 03-graficos 04-broll 05-edicao; do baixar prompts/$n.md; done; baixar CUIDADOS.md
```

Cada arquivo de `prompts/` começa dizendo onde rodar, o que é pago e o que fazer no grátis, e o que a etapa entrega.
Depois vêm os pedidos em blocos. Exemplo, o 1º pedido da etapa 1:

```text
/browser Procure vídeos sobre <TEMA DO SEU CANAL> publicados no YouTube nos últimos 7 dias.
Encontre 3 assuntos que estão chamando atenção em canais DIFERENTES.
Para cada assunto, mostre uma tabela com: título do vídeo, canal, visualizações,
data de publicação e link. Depois sugira UM assunto para o meu próximo episódio
e diga por quê, em 3 frases.
```

**Conferência:** `ls prompts | wc -l` → `5`.

### Passo 10 — o primeiro episódio de verdade

**Objetivo:** usar o kit montado. **Quem:** 🤖 no Antigravity + ⚙️ o conferidor + 🧠 você decide.

Antes de começar:

- Abra a pasta `meu-kit` como pasta de trabalho no Antigravity, para o agente salvar os arquivos dentro dela.
  Se ele salvar em outro lugar, mova os arquivos para `meu-kit`.
- Copie os modelos, para não estragá-los: `cp modelos/episodio.md episodio.md; cp modelos/placar.md placar.md`.

| Etapa | No Antigravity | Na pasta `meu-kit` |
|---|---|---|
| 1 | `prompts/01-pesquisa.md`, pedidos 1 e 2 → `pesquisa.csv` | `python3 ritmo.py pesquisa.csv --alvo "<trecho>"` |
| 2 | `prompts/02-roteiro.md` → `episodio.md` | `python3 checar_roteiro.py episodio.md --tempos` (nota ≥ 6) |
| 3 | `prompts/03-graficos.md` → 4 gráficos com gatilho | o mesmo `checar_roteiro.py`, item 3 |
| 4 | `prompts/04-broll.md` → `broll.csv` | `python3 checar_broll.py broll.csv --roteiro episodio.md` |
| 5 | `prompts/05-edicao.md` → narração; transcreva para `narracao.srt` | `python3 tempos.py episodio.md narracao.srt --previsto 1=<s>` |

No `--previsto`, cada número é o segundo em que o gráfico aparece hoje na sua edição (`1=40 2=56` = gráfico 1 aos
40 s, gráfico 2 aos 56 s). Na primeira vez, use a estimativa do `checar_roteiro.py --tempos`.

Filme o teste e preencha o `placar.md` antes da etapa 5. O `[RESULTADO: …]` só se preenche depois de filmar.

**Conferência:** na etapa 1, leia a linha `Leitura` do `ritmo.py` (ele sai com 0 mesmo quando o vídeo está abaixo do
normal). Nas etapas 2, 4 e 5, o conferidor sai com 0 (`echo $?` → `0`). No fim, você assistiu à prévia com som e
aprovou antes de exportar.

## 5. Agendamento e monitoramento

Nenhum. O kit não roda sozinho: ele trabalha por episódio, quando você pede. Não há timer, serviço nem log.

- **Como saber se passou:** o código de saída de cada conferidor (`0` passou, `1` tem ✘ para corrigir).
- **Ritmo sugerido:** no plano grátis a cota renova por semana, então faça a pesquisa (etapa 1) no dia em que a cota
  volta.
- **Para parar:** não há o que parar; apague a pasta se não quiser mais.

## 6. Quando der errado

| Você vê | Por quê | Correção |
|---|---|---|
| `could not convert string to float: '<views>'` (ou `'<0'` no `checar_broll.py`) | você rodou o conferidor no modelo em branco | rode no seu arquivo preenchido, não em `modelos/` |
| `ModuleNotFoundError: No module named 'checar_broll'` nos testes | falta um dos 4 scripts na pasta | crie os vazios: `touch ritmo.py checar_roteiro.py checar_broll.py tempos.py` (passo 3) |
| `✘ faltam colunas no cabeçalho: horas` | o agente salvou o CSV com outro cabeçalho | peça de novo "com o cabeçalho titulo,canal,views,horas" |
| `✘ linha 3: horas tem de ser maior que zero` | vídeo recém-publicado com 0 h | use pelo menos 1 h ou tire a linha |
| `✘ nenhum título contém: …` | o `--alvo` não bate com o título | use um trecho menor do título |
| `Leitura: sem base` (com `--alvo`) ou `—` na coluna das vezes | só 1 vídeo daquele canal no CSV | peça mais 8 vídeos recentes do mesmo canal |
| Item 3 com "(ambíguo)" | o trecho aparece duas vezes na fala | aumente o trecho até ele aparecer uma vez só |
| `✘ gráfico n: … não foi falado na narração` | a fala mudou depois do roteiro | copie o gatilho da fala nova para o `[GRÁFICO n]` |
| `✘ sem autorização de reúso` | não se sabe se o criador libera o clipe | ache a licença CC BY ou o texto do criador, ou troque o clipe |
| `FAILED (errors=6)` antes de o agente escrever o script | o arquivo ainda está vazio; é o esperado | siga até o agente terminar e rode de novo |
| `AttributeError` nos testes (caminho "construir") | o script não tem a função com o nome que o teste usa | cole o erro para o agente: "use o nome que o teste pede" |
| `baixar: command not found` | você abriu outra janela do terminal | repita as linhas `RAW=…` e `baixar() …` do passo 1 |

## 7. Próximos passos

- **Outro formato:** mude `PALAVRAS_POR_MIN` e a faixa de duração no `checar_roteiro.py` (por exemplo, 0,5 a 1 min para
  Shorts), rode os testes e ajuste o que quebrar.
- **Outro limite de clipe:** `DUR_MIN`, `DUR_MAX`, `IDEAL_MIN`, `IDEAL_MAX` no topo do `checar_broll.py`.
- **Outro app de agente:** os conferidores não dependem do Antigravity. Use os mesmos CSV e roteiro com o Claude Code, o
  Codex ou outro agente, trocando só os prompts.
- **Novo conferidor:** escreva o teste primeiro em `tests/test_kit.py`, depois o script, e acrescente a linha na tabela
  do passo 10.
