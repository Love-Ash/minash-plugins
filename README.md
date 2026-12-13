<div align="center">

<img src="docs/minash.png" alt="Minash Plugins" width="760">

### Check slides, totals and AI answers

[Codex](#codex) · [Claude Code](#claude-code) · [ChatGPT](#chatgpt) · [한국어](README.ko.md)

</div>

## See how it works

<details>
<summary><img src="docs/archforge.png" width="28" align="absmiddle" alt="">　<strong>Archforge</strong>　Check slide layouts</summary>

PowerPoint opens this deck without a warning. Archforge flags a line through the text and a label that blends into the background.

<p align="center"><img src="https://raw.githubusercontent.com/Love-Ash/archforge/2ea22a78b5a886cfe6bd33f4b7458e8d7ccbf07e/docs/assets/showcase-en.gif" width="720" alt="Archforge flags layout and contrast issues in a sample deck, then shows the corrected slides."></p>

[Check a deck in your browser](https://love-ash.github.io/archforge/) · [Source](https://github.com/Love-Ash/archforge)

</details>

<details>
<summary><img src="docs/check-my-totals.png" width="28" align="absmiddle" alt="">　<strong>Check My Totals</strong>　Trace a change in totals</summary>

Three rows dropped out of the order list. One amount was blank and another said `oops`. The second `A02` row explains the entire 200.20 difference.

<p align="center"><img src="https://raw.githubusercontent.com/Love-Ash/check-my-totals/8be1cdd0205c933bb4bed5faeb63671d5011d5ad/docs/assets/demo.gif" width="720" alt="Seven orders become four. One removed row accounts for the difference of 200.20."></p>

[Compare the sample tables](https://github.com/Love-Ash/check-my-totals#where-did-20020-go) · [Source](https://github.com/Love-Ash/check-my-totals)

</details>

<details>
<summary><img src="docs/dont-just-agree.png" width="28" align="absmiddle" alt="">　<strong>Don't Just Agree</strong>　Recheck a claim</summary>

> You said 75% of the seats were filled. We filled 9 of 10 seats in one room and 30 of 50 in the other. Was it 75%?

The two room percentages average 75%. Count the seats and you get 39 out of 60, or 65%.

<p align="center"><img src="https://raw.githubusercontent.com/Love-Ash/dont-just-agree/41b3fc1d934f106fe27b629989e5e895eef5b130/docs/assets/demo.gif" width="720" alt="A 10-seat room and a 50-seat room have 39 occupied seats in total."></p>

[Try five more cases](https://github.com/Love-Ash/dont-just-agree/blob/main/EXAMPLES.md) · [Source](https://github.com/Love-Ash/dont-just-agree)

</details>

## Install

Add the catalog once in your terminal. Then expand the list for your app and run the command for the plugin you want.

<details>
<summary>Archforge prerequisite for Codex and Claude Code</summary>

To check a local PowerPoint file, install the [Archforge 1.0.0 command-line tool](https://pypi.org/project/archforge/1.0.0/) where you run Codex or Claude Code.

```sh
python -m pip install archforge==1.0.0
archforge --version
```

</details>

### Codex

```sh
codex plugin marketplace add Love-Ash/minash-plugins
```

<details>
<summary>Codex install commands</summary>

```sh
codex plugin add archforge@minash
```

```sh
codex plugin add check-my-totals@minash
```

```sh
codex plugin add dont-just-agree@minash
```

Check My Totals reads local CSV and TSV files with Python 3.10 or later.

</details>

### Claude Code

```sh
claude plugin marketplace add Love-Ash/minash-plugins
```

<details>
<summary>Claude Code install commands</summary>

```sh
claude plugin install archforge@minash
```

```sh
claude plugin install check-my-totals@minash
```

```sh
claude plugin install dont-just-agree@minash
```

For Check My Totals, paste a few rows from each table into the chat. Use the same alias for a given ID in both tables.

</details>

### ChatGPT

On ChatGPT web, choose `Plugins → Add ZIP file` and upload one of these ZIPs without unpacking it. Availability depends on your account and workspace.

[Archforge](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/archforge.zip) · [Check My Totals](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/check-my-totals.zip) · [Don't Just Agree](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/dont-just-agree.zip)

Web plugins review only what you share in chat. To update a plugin, import the latest ZIP.

---

<div align="center">

[Versions](docs/sources.md) · [Privacy](docs/chatgpt.md) · [Issues](https://github.com/Love-Ash/minash-plugins/issues) · [minash.ai](https://minash.ai)

</div>
