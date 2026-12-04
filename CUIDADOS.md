# Cuidados antes de começar

## 1. O que roda no plano grátis (documentação oficial, conferida em 04/12/2026)

| Recurso usado no fluxo | Grátis e Google AI Plus | Google AI Pro (pago) | Google AI Ultra |
|---|---|---|---|
| App Antigravity, layout **Knowledge Work** | sim | sim | sim |
| Modelo **Gemini 4 Hydrogen** | sim (padrão) | sim | sim |
| `/browser` (subagente de navegador) | sim | sim | sim |
| Modelo **Gemini 4 Neon** e **Gemini 4 Carbon** | não | sim | sim |
| **Orchestrator** (Neon planeja, Hydrogen executa) | não | sim | sim |
| **Claude Sonnet 5.5 / Opus 5.5** dentro do app | não | sim (assinatura paga, não teste) | sim |
| `/swarm` (vários agentes ao mesmo tempo) | não | sim (prévia) | sim (prévia) |

No grátis a cota renova **por semana**; no Pro e no Ultra, a cada 5 horas até o limite semanal. Fontes:
[Choose a model](https://antigravity.google/docs/models), [Plans](https://antigravity.google/docs/plans),
[/browser](https://antigravity.google/docs/commands/browser), [Swarm](https://antigravity.google/docs/swarm).

**Resumo honesto:** o fluxo inteiro, do jeito que aparece em vídeos de demonstração (Orchestrator, Neon e `/swarm`), pede plano
pago. No grátis dá para fazer as 5 etapas com o Hydrogen, uma coisa por vez, e cada prompt deste kit diz como.

## 2. Este kit não testou o Antigravity

O Antigravity não está instalado na máquina onde o kit foi feito. As "saídas reais" deste repositório são dos nossos 4
scripts (`ritmo.py`, `checar_roteiro.py`, `checar_broll.py`, `tempos.py`), que rodam no seu computador e não dependem do
Antigravity. O que o app faz vem da documentação oficial.

## 3. B-roll de outros canais

Clipe de outro canal só entra com autorização: licença Creative Commons – Atribuição, texto do criador liberando ou
permissão por escrito. "Só 6 segundos" não é autorização. O `checar_broll.py` barra a linha sem a coluna `reuso`.

## 4. Resultado de teste não se inventa

O roteiro sai com `[RESULTADO: …]` em branco. Preencha só depois de filmar. Se um modelo errou, mostre o erro.

## 5. Números de views envelhecem

Anote a hora em que conferiu. Views por hora de um vídeo de 2 horas e de um de 2 dias não se comparam bem; use vídeos
recentes do mesmo canal.

## 6. Cota

Cada agente de um `/swarm` gasta cota como uma conversa própria. Comece pequeno: um assunto, três canais, quatro gráficos.
