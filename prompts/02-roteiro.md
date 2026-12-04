# Etapa 2 — Roteiro: aprenda com quem já faz bem e escreva o seu

**Onde:** Google Antigravity 2.0.
**Plano:** o `/swarm` (vários agentes ao mesmo tempo) e o modelo Gemini 4 Neon são dos planos **Google AI Pro e Ultra**.
No plano grátis faça a mesma coisa em sequência, um canal por vez, com o Gemini 4 Hydrogen: demora mais e gasta menos cota.
**Sai daqui:** uma skill de roteiro sua (reutilizável) e o arquivo `episodio.md`.

## Prompt 1 — como os bons canais contam a história (`/swarm`)

```prompt
/swarm Para cada canal desta lista: <LINK CANAL 1>, <LINK CANAL 2>, <LINK CANAL 3>,
encontre 2 vídeos recentes que foram MELHOR que o normal do próprio canal.
Leia as transcrições e me mostre como cada episódio anda, da primeira frase ao fim:
como abre, quando explica a notícia, quando mostra algo na tela, como fecha.
Escolha um momento que explica uma ideia difícil muito bem e me dê o link com o tempo.
Um agente por canal.
```

## Prompt 2 — vire isso uma skill sua

```prompt
Compare as 6 transcrições. Quais técnicas servem para o MEU canal e em que momento
do vídeo usar cada uma? Salve como uma skill de roteiro reutilizável, com um exemplo
ORIGINAL para cada técnica (não copie frases dos vídeos).
```

## Prompt 3 — o episódio

```prompt
Use a nossa skill de roteiro para escrever o episódio completo sobre <ASSUNTO>.
Crie um gancho original. Explique a notícia em português simples.
Depois conduza quem assiste pelo nosso teste: <O TESTE DA ETAPA 1>.
Narração de conversa. Use estas marcações no texto:
[TELA: …] onde quem assiste precisa ver algo;
[BROLL: …] onde cabe um clipe curto;
[RESULTADO: …] em branco, para eu preencher depois de filmar o teste.
Feche com o que a pessoa leva e uma pergunta de verdade.
Salve como episodio.md.
```

Confira no seu computador:

```bash
python3 checar_roteiro.py episodio.md
```

Nota 6 ou 7 de 7 = pode seguir. Os itens com ✘ dizem como corrigir.
**Os resultados do teste ficam em branco até você filmar.** Roteiro com resultado inventado engana quem assiste.
