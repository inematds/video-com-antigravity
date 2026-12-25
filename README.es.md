# Del tema al video con Google Antigravity 2.0

[![Del tema al video con Antigravity](guia/assets/banner-es.jpg)](https://inematds.github.io/video-com-antigravity/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Google Antigravity 2.0 es la app de agentes de Google, y tiene una pantalla para quien no programa (el layout Knowledge Work). Con ella se
puede hacer un episodio de YouTube en 5 etapas: encontrar el tema, escribir el guion, crear los gráficos animados, buscar los
clips de apoyo (B-roll) y montar el MP4 en 1080p. Este kit trae los 5 prompts en portugués, las plantillas del guion y del marcador,
y 4 verificadores que corren en tu computadora y detectan los errores más comunes antes de que gastes cuota. Solo necesita Python 3.

> **Importante:** este kit **no probó Antigravity**: no está instalado en la máquina donde se hizo el kit. Lo que hace la app
> viene de la [documentación oficial](https://antigravity.google/docs). Las "salidas reales" de este repositorio son de nuestros 4 scripts.
> **Plan:** Gemini 4 Hydrogen está en todos los planes, incluido el gratuito. Neon, Orchestrator y `/swarm` son de los planes
> Google AI Pro y Ultra. Cada prompt dice cómo hacerlo en el gratuito. Tabla completa en [`CUIDADOS.md`](CUIDADOS.md) (en portugués).

## 📖 Guía de uso

Guía completa (landing + paso a paso): **https://inematds.github.io/video-com-antigravity/guia/es/**

🎬 Video: https://www.youtube.com/watch?v=FGEhgBlD1Hk (para quien empieza)
🎬 Video: https://www.youtube.com/watch?v=5CxE1HL8L00 (lo que mostró la demostración)

🛠️ Construir desde cero (playbook): [`PLAYBOOK.md`](PLAYBOOK.md) (en portugués), de la carpeta vacía al kit verificado, con los comandos, los prompts y las pruebas.

## Cuánto cuesta

La guía y el kit son gratis, y el plan gratuito de Google Antigravity ya hace las 5 etapas, con un límite de uso que se renueva cada semana. Las funciones avanzadas requieren Google AI Pro o Ultra: revisa el precio en el sitio oficial. El kit no llama a ninguna API ni cobra por uso.

- **🧠 IA:** En Antigravity, la IA investiga, escribe el guion, crea los gráficos, busca clips y monta el video. Todo eso gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Los 4 verificadores se ejecutan en tu computador solo con Python 3. No llaman a ninguna IA ni a internet. Si una IA los ejecuta y explica el resultado, gasta el límite de su propio plan.

## Qué incluye el kit

Este kit te ayuda a llevar un tema de la semana hasta el video listo en Google Antigravity, con pedidos listos y verificadores que detectan los errores más comunes. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Cinco etapas de pedidos listos](prompts/)**: traen los textos para pegar en Antigravity: investigación, guion, gráficos, clips de apoyo y edición.
- **[Verificador de audiencia](ritmo.py)**: calcula las vistas por hora y compara cada video con lo normal del mismo canal.
- **[Verificador de guion](checar_roteiro.py)**: pone una nota de 0 a 7 a puntos como el gancho, las marcas de pantalla, la duración y la pregunta final, y dice cómo corregir.
- **[Verificador de clips](checar_broll.py)**: bloquea en tu lista el clip sin la autorización de reutilización anotada, sin comprobación o con una duración fuera de 3 a 10 segundos.
- **[Verificador del tiempo de los gráficos](tempos.py)**: lee los subtítulos de la narración y muestra en qué segundo debe aparecer cada gráfico.
- **[Plantillas para completar](modelos/)**: dan el formato del guion, del marcador de la prueba, de la investigación de videos y de la lista de clips.

**Lo que viene incluido**

- **[Ejemplo de episodio](exemplos/)**: muestra un guion, hojas de cálculo y subtítulos ficticios, con la respuesta de cada verificador.
- **[Hoja de cuidados (en portugués)](CUIDADOS.md)**: explica qué corre en el plan gratuito y en el de pago, cuándo se puede usar un clip y por qué no inventar un resultado.
- **[Manual para armar el kit (en portugués)](PLAYBOOK.md)**: enseña a rehacer el kit desde una carpeta vacía, con comandos y comprobación de los pasos.
- **[Pruebas de los verificadores](tests/test_kit.py)**: comprueban con 22 pruebas automáticas si los cuatro verificadores responden como deberían.

## El proceso, de principio a fin

Quién lo hace: 🧠 tú · ⚙️ script de este kit · 🤖 el agente en Antigravity

| # | Paso | Comando / archivo | Quién |
|---|---|---|---|
| 1 | Pedir 3 temas de la semana con tracción, con enlaces y views | `/browser …` ([`prompts/01-pesquisa.md`](prompts/01-pesquisa.md), en portugués) | 🤖 |
| 2 | Comprobar si el video campeón realmente explota o es solo un canal grande (views por hora × mediana del canal) | `python3 ritmo.py pesquisa.csv --alvo "título"` | ⚙️ |
| 3 | Elegir la pregunta que se puede probar en pantalla | prompt 3 de la etapa 1 | 🧠 + 🤖 |
| 4 | Estudiar cómo 3 buenos canales cuentan la historia y guardarlo como skill de guion | `/swarm …` ([`prompts/02-roteiro.md`](prompts/02-roteiro.md), en portugués) | 🤖 |
| 5 | Escribir el episodio con `[TELA]`, `[BROLL]` y `[RESULTADO]` en blanco | plantilla [`modelos/episodio.md`](modelos/episodio.md) (en portugués) | 🤖 |
| 6 | Revisar el guion: gancho, pantallas, disparadores, B-roll, duración, resultado en blanco, pregunta en el cierre (nota 0–7) | `python3 checar_roteiro.py episodio.md --tempos` | ⚙️ |
| 7 | Marcar 4 gráficos con la palabra disparadora y generar las animaciones 16:9 | [`prompts/03-graficos.md`](prompts/03-graficos.md) (en portugués) | 🤖 |
| 8 | Buscar un clip de ~6 s para cada hueco, con otro agente verificando el tiempo | `/swarm …` ([`prompts/04-broll.md`](prompts/04-broll.md), en portugués) | 🤖 |
| 9 | Revisar los clips: enlace, duración, **autorización de reutilización**, verificado | `python3 checar_broll.py broll.csv --roteiro episodio.md` | ⚙️ |
| 10 | Filmar la prueba y completar el marcador | [`modelos/placar.md`](modelos/placar.md) (en portugués) | 🧠 |
| 11 | Generar la narración, montar y pedir la vista previa | [`prompts/05-edicao.md`](prompts/05-edicao.md) (en portugués) | 🤖 |
| 12 | Comprobar el segundo exacto de cada disparador en la narración (pronto/tarde) | `python3 tempos.py episodio.md narracao.srt --previsto 1=12` | ⚙️ |
| 13 | Ver la apertura con sonido, ajustar y exportar el MP4 1080p aprobado | "Segure essa revelação até eu dizer…" | 🧠 + 🤖 |

## Qué hay aquí

| Archivo | Para qué |
|---|---|
| `prompts/01…05` | Los 5 prompts en PT, uno por etapa, con el plan que pide cada uno y la alternativa en el gratuito (en portugués) |
| `ritmo.py` | Views por hora y cuántas veces eso es la mediana del canal (1,5x o más = por encima de lo normal) |
| `checar_roteiro.py` | 7 ítems, nota 0–7; `--tempos` estima cuándo revela cada gráfico; sale con 0 si la nota es ≥ 6 |
| `checar_broll.py` | Bloquea clip sin autorización de reutilización, sin verificación, fuera de 3–10 s; `--roteiro` los pone en orden |
| `tempos.py` | Lee el subtítulo de la narración y dice el segundo de cada palabra disparadora; `--previsto` dice si está pronto o tarde |
| `modelos/` | `episodio.md`, `placar.md`, `pesquisa.csv`, `broll.csv` (en portugués) |
| `exemplos/` | Episodio de ejemplo (nota 7/7, resultados en blanco), CSVs y subtítulo de ejemplo, `saidas.txt` (en portugués) |
| `CUIDADOS.md` | Qué corre en el gratuito, reutilización de clips, resultado que no se inventa, cuota (en portugués) |
| `tests/` | 22 pruebas: `python3 -m unittest discover -s tests -t .` |

Salida real (de `ritmo.py`, con el CSV de ejemplo):

```text
Alvo: Notícia A: IA lê conta de luz (exemplo)
  302.000 views em 23 h = 13.130 views por hora
  Mediana dos outros vídeos do canal: 8.000 views por hora
  Leitura: 1.6x — ACIMA do normal do canal
```

En el mismo CSV, el video del canal pequeño hace solo 1.750 views por hora, pero eso es **12,8x** lo normal de él: el tema pegó allí.
Todas las salidas: [`exemplos/saidas.txt`](exemplos/saidas.txt) (en portugués).

## Mantenimiento

```bash
python3 -m unittest discover -s tests -t .
# depois de mudar um script ou exemplo, regenere exemplos/saidas.txt com os 4 comandos que estão no topo de cada bloco dele
```

## Fuentes

- Documentación oficial de Google Antigravity: [modelos y Orchestrator](https://antigravity.google/docs/models),
  [planes](https://antigravity.google/docs/plans), [`/browser`](https://antigravity.google/docs/commands/browser),
  [`/swarm`](https://antigravity.google/docs/swarm), [primeros pasos](https://antigravity.google/docs/getting-started).
- Flujo de 5 etapas inspirado en una demostración pública en video (diciembre de 2026); prompts reescritos en portugués por INEMA.

## Licencia

MIT. Kit gratuito de [INEMA.CLUB](https://inema.club).
