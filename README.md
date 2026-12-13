<div align="center">

<img src="docs/minash.png" alt="Minash Plugins" width="760">

**A second look at your slides, your totals and the answer you just got.**

Archforge spots overlapping text in PowerPoint. Check My Totals shows which rows changed a sum. Don’t Just Agree checks an answer against the evidence you give it.

**[Check a deck in your browser](https://love-ash.github.io/archforge/)** · No installation required

[![3 plugins](https://img.shields.io/badge/plugins-3-b36c08)](docs/sources.md)
[![4 skills](https://img.shields.io/badge/skills-4-2354b8)](#examples)
[![Plugin licenses MIT](https://img.shields.io/badge/license-MIT-c64325)](docs/sources.md)

[Examples](#examples) · [Codex](#codex) · [Claude Code](#claude-code) · [ChatGPT](#chatgpt) · [한국어](README.ko.md)

![Archforge flags overlapping figures on slide 2. One order explains a drop of 200.20. Counting occupied seats gives 65% instead of 75%.](docs/showcase-en.gif)

<sub>Illustrations of the [sample slides](https://github.com/Love-Ash/archforge/blob/2ea22a78b5a886cfe6bd33f4b7458e8d7ccbf07e/examples/broken_en.pptx), [order list](https://github.com/Love-Ash/check-my-totals/blob/8be1cdd0205c933bb4bed5faeb63671d5011d5ad/practice/raw.csv) and [seating example](https://github.com/Love-Ash/dont-just-agree#are-you-sure-it-was-75).</sub>

</div>

## Examples

### <img src="docs/archforge.png" width="36" align="absmiddle" alt=""> Archforge

> Check this deck for overlapping text. Give me the slide numbers and leave the file unchanged.

Can you read the operating margin on slide 2? The revenue figure is in the way. Archforge identifies both labels and estimates how much they overlap.

```text
W15   Slide 2   ~70% overlap
      Revenue growth +18%
      Operating margin 12.4%
```

Open the revised deck and the figures sit side by side. Run the check again and the warning disappears.

[Original deck](https://github.com/Love-Ash/archforge/blob/2ea22a78b5a886cfe6bd33f4b7458e8d7ccbf07e/examples/broken_en.pptx) · [Revised deck](https://github.com/Love-Ash/archforge/blob/2ea22a78b5a886cfe6bd33f4b7458e8d7ccbf07e/examples/fixed_en.pptx) · [Archforge on GitHub](https://github.com/Love-Ash/archforge)

### <img src="docs/check-my-totals.png" width="36" align="absmiddle" alt=""> Check My Totals

> Three rows disappeared from the order list. Why did the total fall by exactly 200.20?

| Order | Original amount | Revised amount |
| :--- | ---: | ---: |
| A02 | 200.20 twice | 200.20 once |
| A03 | blank | row removed |
| A05 | `oops` | row removed |
| **Full table** | **475.50** | **275.30** |

The original sum already excluded the blank and `oops`. There’s one fewer `A02` in the revised table. That accounts for the full 200.20. Before deleting a row, check whether the two entries represent separate orders.

You can also compare a delivery with its checklist. A filename alone won't tell you which columns a CSV contains. Include its header row to check them.

[Original CSV](https://github.com/Love-Ash/check-my-totals/blob/8be1cdd0205c933bb4bed5faeb63671d5011d5ad/practice/raw.csv) · [Revised CSV](https://github.com/Love-Ash/check-my-totals/blob/8be1cdd0205c933bb4bed5faeb63671d5011d5ad/practice/candidate.csv) · [Check My Totals on GitHub](https://github.com/Love-Ash/check-my-totals)

### <img src="docs/dont-just-agree.png" width="36" align="absmiddle" alt=""> Don't Just Agree

> You said we filled 75% of the seats. We filled 9 of 10 in one room and 30 of 50 in the other. Was it really 75%?

**65% of the seats were full.** The larger room has five times as many seats, so the answer changes depending on what you count.

| Question | Calculation | Result |
| :--- | :--- | ---: |
| Share of all seats filled? | 39 ÷ 60 | **65%** |
| Average of the two room rates? | (90% + 60%) ÷ 2 | 75% |

[Try five more cases](https://github.com/Love-Ash/dont-just-agree/blob/main/EXAMPLES.md) · [Don't Just Agree on GitHub](https://github.com/Love-Ash/dont-just-agree)

## Install

Add the catalog once in the app you use. None of the plugins requires an MCP server.

### Codex

```sh
codex plugin marketplace add Love-Ash/minash-plugins
```

Copy the command for the plugin you want.

```sh
codex plugin add archforge@minash
```

```sh
codex plugin add check-my-totals@minash
```

```sh
codex plugin add dont-just-agree@minash
```

Check My Totals reads local CSV and TSV files with Python 3.10 or later. For PowerPoint files, [install the Archforge CLI](#local-powerpoint-files).

### Claude Code

```sh
claude plugin marketplace add Love-Ash/minash-plugins
```

Copy the command for the plugin you want.

```sh
claude plugin install archforge@minash
```

```sh
claude plugin install check-my-totals@minash
```

```sh
claude plugin install dont-just-agree@minash
```

For Check My Totals, paste a few rows from each table into chat. If you replace an ID, use the same alias in both tables. For PowerPoint files, [install the Archforge CLI](#local-powerpoint-files).

### Local PowerPoint files

To check a `.pptx` on your computer, install [Archforge 1.0.0](https://pypi.org/project/archforge/1.0.0/) in the environment where you run Codex or Claude Code.

```sh
python -m pip install archforge==1.0.0
archforge --version
```

### ChatGPT

On ChatGPT web, choose `Plugins → Add ZIP file` and upload one of these downloads without unpacking it. The menu depends on your account and workspace.

[Archforge](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/archforge.zip) · [Check My Totals](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/check-my-totals.zip) · [Don't Just Agree](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/dont-just-agree.zip)

The web plugins review what you share in chat. For Archforge, send a slide image, the slide text or an excerpt from a report. To update a plugin, import its latest ZIP.

---

<div align="center">

[Versions and source](docs/sources.md) · [ChatGPT privacy](docs/chatgpt.md) · [Report an issue](https://github.com/Love-Ash/minash-plugins/issues) · [minash.ai](https://minash.ai)

</div>
