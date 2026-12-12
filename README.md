<p align="center"><img src="docs/minash.png" width="100%" alt="Minash Plugins. Three black cats on yellow, blue and red."></p>

<div align="center">

[Codex](#codex)　 · 　[Claude Code](#claude-code)　 · 　[ChatGPT](#chatgpt)　 · 　[한국어](README.ko.md)

</div>

## What are you checking?

| | Plugin | What it checks |
|:--:|:--|:--|
| <a href="https://github.com/Love-Ash/archforge"><img src="docs/archforge.png" width="46" alt=""></a> | [Archforge](https://github.com/Love-Ash/archforge) | Find the slide where a text box covers the chart. |
| <a href="https://github.com/Love-Ash/check-my-totals"><img src="docs/check-my-totals.png" width="46" alt=""></a> | [Check My Totals](https://github.com/Love-Ash/check-my-totals) | Track a change in a total back to individual rows. |
| <a href="https://github.com/Love-Ash/dont-just-agree"><img src="docs/dont-just-agree.png" width="46" alt=""></a> | [Don't Just Agree](https://github.com/Love-Ash/dont-just-agree) | Check a disputed answer against the evidence you supplied. |

Archforge checks local PowerPoint files in either app. Install [Archforge 1.0.0](https://pypi.org/project/archforge/1.0.0/) separately and check `archforge --version` in the same terminal.

## Codex

Add the catalog once in your terminal.

```sh
codex plugin marketplace add Love-Ash/minash-plugins
```

Run just the lines you need.

```sh
codex plugin add archforge@minash
```
```sh
codex plugin add check-my-totals@minash
```
```sh
codex plugin add dont-just-agree@minash
```

Check My Totals can compare local CSV and TSV files in Codex. You’ll need Python 3.10 or later. [Try the two sample exports](https://github.com/Love-Ash/check-my-totals#where-did-20020-go).

## Claude Code

Add the catalog once in your terminal.

```sh
claude plugin marketplace add Love-Ash/minash-plugins
```

Run just the lines you need.

```sh
claude plugin install archforge@minash
```
```sh
claude plugin install check-my-totals@minash
```
```sh
claude plugin install dont-just-agree@minash
```

In Claude Code, paste a few rows from each table into the chat. Replace sensitive identifiers with the same aliases in both tables.

## ChatGPT

Choose a ZIP for the task at hand. On ChatGPT web, open Plugins, choose `Add ZIP file` and upload the ZIP without unpacking it. Availability depends on your account and workspace settings.

| Download | What to share in chat |
|:--|:--|
| [Archforge ↓](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/archforge.zip) | Slide text, a visible slide image or a pasted report |
| [Check My Totals ↓](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/check-my-totals.zip) | Two short tables or a checklist pasted into chat |
| [Don't Just Agree ↓](https://github.com/Love-Ash/minash-plugins/raw/refs/heads/main/downloads/dont-just-agree.zip) | A claim and its evidence in the same message |

These editions work with what you share in chat. They can’t open files on your computer or run the local checks. Download a fresh copy for updates.

## Try it

Ask Don't Just Agree a question you can check by hand.

> You said 75% of the seats were filled. We filled 9 of 10 seats in the small room and 30 of 50 in the main hall. Was it 75%?

Averaging the two room percentages gives 75%. Counting seats gives 39 out of 60, or 65%.

---

[Versions and source](docs/sources.md) · [Chat privacy](docs/chatgpt.md) · [Report an issue](https://github.com/Love-Ash/minash-plugins/issues) · [minash.ai](https://minash.ai)
