# Etapa 3 — Gráficos animados que entram na palavra certa

**Onde:** Google Antigravity 2.0. **Modelo:** um modelo forte em design (no vídeo de referência, o Gemini 4 Neon, que é dos
planos **Pro e Ultra**). No grátis, o Hydrogen também escreve animação em HTML; o acabamento costuma pedir mais rodadas.
**Sai daqui:** 4 gráficos 16:9 que você assiste no navegador, cada um com a sua palavra-gatilho marcada no roteiro.

## Prompt 1 — escolher os momentos e as palavras

```prompt
Leia o episodio.md e escolha 4 momentos em que uma animação deixaria a história
mais fácil de entender. Para cada um: cite a frase exata da narração e a palavra
ou expressão em que o visual principal deve se revelar.
Marque no roteiro, logo antes da frase, assim: [GRÁFICO 1: "palavra-gatilho"].
Use só fatos e números que estão no roteiro e nas fontes dele.
```

Confira os gatilhos:

```bash
python3 checar_roteiro.py episodio.md --tempos
```

## Prompt 2 — os 4 gráficos

```prompt
Crie 4 gráficos animados 16:9, cada um num arquivo HTML que eu abro no navegador,
com acabamento de portfólio de motion designer.
Cada quadro: um ponto de foco claro, uma composição de abertura forte e um quadro
final que fica parado tempo bastante para ler.
O movimento segue a ideia: afastar devagar mostra escala; uma forma que se
transforma explica como algo funciona.
Os 4 no mesmo estilo: <SEU ESTILO — ex.: fundo branco quente, muito espaço,
formas geométricas nítidas, sombras leves, poucas cores de destaque>.
Na tela, só nomes e números essenciais.
Cada animação no tempo da sua frase. Entregue as 4 na ordem do roteiro.
```

## Prompt 3 — ajuste fino (o mais usado)

Toque a prévia junto com a narração. Se o gráfico entrar cedo, selecione as palavras no roteiro e diga:

```prompt
Segure essa revelação até eu dizer "<palavras>".
```

Com a narração pronta, o `tempos.py` diz o segundo exato de cada gatilho (veja a etapa 5).
