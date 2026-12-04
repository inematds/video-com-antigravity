# Etapa 4 — B-roll: um clipe curto para cada buraco

**Onde:** Google Antigravity 2.0. **Comando:** `/swarm` (planos **Pro e Ultra**). No grátis: `/browser`, um buraco por vez.
**Sai daqui:** `broll.csv` com um clipe de ~6 s por buraco, conferido e com a autorização de reúso anotada.

## Prompt 1 — buscar os clipes

```prompt
/swarm Leia o episodio.md e encontre os buracos entre os nossos 4 gráficos
(as marcações [BROLL: …]). Para cada buraco, ache um clipe de ~6 segundos no
YouTube que MOSTRE o que a narração está dizendo.
Para cada clipe me dê: a frase do roteiro, o link, início e fim, e ONDE o criador
diz que pode reutilizar (licença Creative Commons, texto da descrição).
Coloque outro agente para abrir cada link e conferir o que aparece de verdade
naqueles segundos.
Salve como broll.csv com o cabeçalho trecho,link,inicio,fim,reuso,conferido.
```

Por que o segundo agente: o título pode ser perfeito e o tempo marcado cair na pessoa falando antes da demonstração.

## Prompt 2 — ordem do roteiro

```prompt
Ponha os clipes conferidos na ordem do roteiro.
```

Confira no seu computador:

```bash
python3 checar_broll.py broll.csv --roteiro episodio.md
```

O script barra: link que não é do YouTube, fim antes do início, clipe com menos de 3 s ou mais de 10 s,
**reúso em branco** e clipe que ninguém abriu.

## Reúso: o que conta

- **Conta:** vídeo com licença *Creative Commons – Atribuição* (aparece na descrição, "Licença"); texto do criador
  liberando reúso; permissão por escrito.
- **Não conta:** "todo mundo usa", "é só 6 segundos", "é notícia". Uso justo depende de cada caso e de cada país.
  Na dúvida, troque por tela sua (você gravando o produto) ou por imagem que você mesmo gera.
- Tire o som original do clipe e deixe a sua narração passar por cima.
