# Etapa 1 — Pesquisa: qual assunto merece o próximo episódio

**Onde:** Google Antigravity 2.0, app. **Comando:** `/browser` (o subagente de navegador abre as páginas por você).
**Plano:** funciona com o modelo Gemini 4 Hydrogen, que está em todos os planos, inclusive o grátis.
**Sai daqui:** 3 assuntos com links, 1 escolhido, e a pergunta que o seu episódio vai responder na tela.

## Prompt 1 — três assuntos com tração

```prompt
/browser Procure vídeos sobre <TEMA DO SEU CANAL> publicados no YouTube nos últimos 7 dias.
Encontre 3 assuntos que estão chamando atenção em canais DIFERENTES.
Para cada assunto, mostre uma tabela com: título do vídeo, canal, visualizações,
data de publicação e link. Depois sugira UM assunto para o meu próximo episódio
e diga por quê, em 3 frases.
```

## Prompt 2 — o número grande é grande mesmo?

300 mil views parece muito, mas num canal enorme pode ser só um dia comum. Compare com o próprio canal:

```prompt
Para o assunto que você indicou, pegue o vídeo principal e mais 8 vídeos recentes
do MESMO canal. Para cada um: visualizações e há quantas horas está no ar.
Monte um CSV com o cabeçalho titulo,canal,views,horas e salve como pesquisa.csv.
```

Depois rode no seu computador:

```bash
python3 ritmo.py pesquisa.csv --alvo "<parte do título>"
```

O `ritmo.py` diz quantas views por hora o vídeo faz e quantas vezes isso é a mediana dos outros vídeos do canal
(1,5x ou mais = acima do normal).

## Prompt 3 — a pergunta que ninguém respondeu

```prompt
Que pergunta esses vídeos deixam sem resposta e que a gente consegue TESTAR na tela?
Proponha um teste lado a lado, simples de filmar, que quem assiste consiga acompanhar.
```

**Cuidado:** número de views muda a cada hora. Anote a hora em que conferiu. Quem confere é você: abra os links.
