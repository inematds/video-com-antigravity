# Etapa 5 — Edição e exportação em 1080p

**Onde:** Google Antigravity 2.0. **Modelo:** no vídeo de referência, o **Orchestrator** (planos **Pro e Ultra**): o Gemini 4
Neon planeja e revisa, o Gemini 4 Hydrogen executa. No grátis, use o Hydrogen direto.
**Sai daqui:** a prévia e o MP4 1080p.

O agente monta o vídeo com ferramentas que roda no seu computador (por exemplo, código e conversores de vídeo). O app não
traz um editor de vídeo pronto. Por isso peça sempre a prévia antes do arquivo final.

## Prompt 1 — montar

```prompt
Transforme o episodio.md num vídeo do YouTube.
Use os 4 gráficos e os clipes do broll.csv para guiar o tom, o ritmo e o estilo.
Gere a narração primeiro, faça uma abertura simples e corte as imagens no tempo da fala.
Use print de notícia onde ajudar, música de fundo baixa e efeitos sonoros discretos.
Tire o som original dos clipes.
Me mostre uma prévia e, quando eu aprovar, exporte em MP4 1080p.
```

Por que a narração vem primeiro: ela é a régua. Manchete e número entram numa palavra exata da fala.

## Prompt 2 — conferir os tempos com número

Transcreva a narração para `narracao.srt` (qualquer transcritor) e rode:

```bash
python3 tempos.py episodio.md narracao.srt --previsto 1=12.0 2=41.5
```

Ele diz em que segundo cada gatilho é falado e se o gráfico está cedo ou tarde.

## Antes de exportar

1. Assista à abertura uma vez COM som.
2. Ajuste qualquer revelação adiantada ("segure até eu dizer…").
3. Exporte só o corte aprovado.

## Exercício rápido

Pegue UMA frase do seu roteiro e faça UM gráfico entrar nela. Marque `[GRÁFICO 1: "a palavra"]`, gere a narração dessa
frase e rode `tempos.py`. Se ele disser "ok, no tempo certo", você já sabe fazer o resto.
