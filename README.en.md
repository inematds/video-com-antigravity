# Going from topic to video with Google Antigravity 2.0

[![From topic to video with Antigravity](guia/assets/banner-en.jpg)](https://inematds.github.io/video-com-antigravity/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Google Antigravity 2.0 is Google's agent app, and it has a screen for people who don't code (the Knowledge Work layout). With it you
can make a YouTube episode in 5 steps: find the topic, write the script, create the animated graphics, fetch the supporting
clips (B-roll) and assemble the MP4 in 1080p. This kit brings the 5 prompts in Portuguese, the templates for the script and the scoreboard,
and 4 checkers that run on your computer and catch the most common mistakes before you spend any quota. It only needs Python 3.

> **Important:** this kit **has not tested Antigravity**: it isn't installed on the machine where the kit was made. What the app does
> comes from the [official documentation](https://antigravity.google/docs). The "real outputs" in this repository come from our 4 scripts.
> **Plan:** Gemini 4 Hydrogen is on every plan, including the free one. Neon, the Orchestrator and `/swarm` are on the Google AI Pro
> and Ultra plans. Each prompt says how to do it on the free plan. Full table in [`CUIDADOS.md`](CUIDADOS.md) (in Portuguese).

## 📖 Usage guide

Full guide (landing + step by step): **https://inematds.github.io/video-com-antigravity/guia/en/**

🎬 Video: https://www.youtube.com/watch?v=FGEhgBlD1Hk (for beginners)
🎬 Video: https://www.youtube.com/watch?v=5CxE1HL8L00 (what the demo showed)

🛠️ Build it from scratch (playbook): [`PLAYBOOK.md`](PLAYBOOK.md) (in Portuguese), from an empty folder to a checked kit, with the commands, prompts and tests.

## How much it costs

The guide and the kit are free, and the free plan of Google Antigravity already does the 5 steps, with a usage limit that renews every week. The advanced features require Google AI Pro or Ultra: check the price on the official site. The kit doesn't call an API or charge per use.

- **🧠 AI:** In Antigravity, the AI researches, writes the script, creates the graphics, finds clips and assembles the video. All of that uses up your plan's limit.
- **⚙️ Software, no AI:** The 4 checkers run on your computer with just Python 3. They don't call AI or the internet. If an AI runs them and explains the result, it uses up its own plan's limit.

## What’s in the kit

This kit helps you take a topic of the week all the way to a finished video in Google Antigravity, with ready-made requests and checkers that catch the most common mistakes. Here’s what you get:

**The main pieces**

- **[Five steps of ready-made requests](prompts/)**: bring the texts to paste into Antigravity: research, script, graphics, supporting clips and editing.
- **[Audience checker](ritmo.py)**: calculates the views per hour and compares each video with the normal for its own channel.
- **[Script checker](checar_roteiro.py)**: scores items like the hook, on-screen marks, length and closing question from 0 to 7, and says how to fix them.
- **[Clip checker](checar_broll.py)**: blocks from your list any clip with no reuse permission noted, that nobody checked, or with a length outside 3 to 10 seconds.
- **[Graphics timing checker](tempos.py)**: reads the narration's subtitles and shows at which second each graphic should appear.
- **[Templates to fill in](modelos/)**: give the format for the script, the test scoreboard, the video research and the clip list.

**What comes with it**

- **[Sample episode](exemplos/)**: shows a fictional script, spreadsheets and subtitles, with each checker's answer.
- **[Care sheet (in Portuguese)](CUIDADOS.md)**: explains what runs on the free plan and on the paid one, when a clip can be used and why you shouldn't invent a result.
- **[Manual for building the kit (in Portuguese)](PLAYBOOK.md)**: teaches you to rebuild the kit from an empty folder, with commands and a check of each step.
- **[Checker tests](tests/test_kit.py)**: verify with 22 automated tests that the four checkers respond as they should.

## The process, from start to finish

Who does it: 🧠 you · ⚙️ script from this kit · 🤖 the agent in Antigravity

| # | Step | Command / file | Who |
|---|---|---|---|
| 1 | Ask for 3 topics of the week with traction, with links and views | `/browser …` ([`prompts/01-pesquisa.md`](prompts/01-pesquisa.md) (in Portuguese)) | 🤖 |
| 2 | Check whether the winning video really takes off or is just a big channel (views per hour × the channel's median) | `python3 ritmo.py pesquisa.csv --alvo "título"` | ⚙️ |
| 3 | Pick the question you can test on screen | prompt 3 of step 1 | 🧠 + 🤖 |
| 4 | Study how 3 good channels tell the story and save it as a script skill | `/swarm …` ([`prompts/02-roteiro.md`](prompts/02-roteiro.md) (in Portuguese)) | 🤖 |
| 5 | Write the episode with `[TELA]`, `[BROLL]` and `[RESULTADO]` left blank | template [`modelos/episodio.md`](modelos/episodio.md) (in Portuguese) | 🤖 |
| 6 | Check the script: hook, screens, triggers, B-roll, duration, blank result, question at the close (score 0–7) | `python3 checar_roteiro.py episodio.md --tempos` | ⚙️ |
| 7 | Mark 4 graphics with the trigger word and generate the 16:9 animations | [`prompts/03-graficos.md`](prompts/03-graficos.md) (in Portuguese) | 🤖 |
| 8 | Fetch a ~6 s clip for each gap, with another agent checking the timing | `/swarm …` ([`prompts/04-broll.md`](prompts/04-broll.md) (in Portuguese)) | 🤖 |
| 9 | Check the clips: link, duration, **reuse permission**, checked | `python3 checar_broll.py broll.csv --roteiro episodio.md` | ⚙️ |
| 10 | Film the test and fill in the scoreboard | [`modelos/placar.md`](modelos/placar.md) (in Portuguese) | 🧠 |
| 11 | Generate the narration, assemble and ask for the preview | [`prompts/05-edicao.md`](prompts/05-edicao.md) (in Portuguese) | 🤖 |
| 12 | Check the exact second of each trigger in the narration (early/late) | `python3 tempos.py episodio.md narracao.srt --previsto 1=12` | ⚙️ |
| 13 | Watch the opening with sound, adjust and export the approved 1080p MP4 | "Segure essa revelação até eu dizer…" | 🧠 + 🤖 |

## What's in here

| File | What for |
|---|---|
| `prompts/01…05` (in Portuguese) | The 5 prompts in Portuguese, one per step, with the plan each one requires and the free-plan alternative |
| `ritmo.py` | Views per hour and how many times that is the channel's median (1.5x or more = above normal) |
| `checar_roteiro.py` | 7 items, score 0–7; `--tempos` estimates when each graphic reveals; exits with 0 if the score is ≥ 6 |
| `checar_broll.py` | Blocks clips without reuse permission, unchecked, or outside 3–10 s; `--roteiro` puts them in order |
| `tempos.py` | Reads the narration subtitles and gives the second of each trigger word; `--previsto` says whether it's early or late |
| `modelos/` (in Portuguese) | `episodio.md`, `placar.md`, `pesquisa.csv`, `broll.csv` |
| `exemplos/` (in Portuguese) | Example episode (score 7/7, blank results), example CSVs and subtitles, `saidas.txt` |
| `CUIDADOS.md` (in Portuguese) | What runs on the free plan, clip reuse, results you don't invent, quota |
| `tests/` | 22 tests: `python3 -m unittest discover -s tests -t .` |

Real output (from `ritmo.py`, with the example CSV):

```text
Alvo: Notícia A: IA lê conta de luz (exemplo)
  302.000 views em 23 h = 13.130 views por hora
  Mediana dos outros vídeos do canal: 8.000 views por hora
  Leitura: 1.6x — ACIMA do normal do canal
```

In the same CSV, the small channel's video gets only 1,750 views per hour, but that is **12.8x** its normal: the topic took off there.
All outputs: [`exemplos/saidas.txt`](exemplos/saidas.txt) (in Portuguese).

## Maintenance

```bash
python3 -m unittest discover -s tests -t .
# depois de mudar um script ou exemplo, regenere exemplos/saidas.txt com os 4 comandos que estão no topo de cada bloco dele
```

## Sources

- Official Google Antigravity documentation: [models and Orchestrator](https://antigravity.google/docs/models),
  [plans](https://antigravity.google/docs/plans), [`/browser`](https://antigravity.google/docs/commands/browser),
  [`/swarm`](https://antigravity.google/docs/swarm), [getting started](https://antigravity.google/docs/getting-started).
- 5-step flow inspired by a public video demonstration (December 2026); prompts rewritten in Portuguese by INEMA.

## License

MIT. Free kit from [INEMA.CLUB](https://inema.club).
