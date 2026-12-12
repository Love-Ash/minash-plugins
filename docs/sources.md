# Versions and source

The two catalogs share the name `minash`. Each client installs only the plugin you choose. The catalog pins remote packages to a reviewed commit. Updating a product repository alone won’t change a pinned installation.

| Plugin | Codex | Claude Code | ChatGPT web |
| :-- | :-- | :-- | :-- |
| Archforge | [1.0.0](../plugins/archforge) | [1.0.0](https://github.com/Love-Ash/archforge/tree/2ea22a78b5a886cfe6bd33f4b7458e8d7ccbf07e/plugins/archforge) | [1.0.1](https://github.com/Love-Ash/archforge/tree/4a002487db55f7ab0fa5fcccc982ca4d151b5233/plugins/archforge) |
| Check My Totals | [0.3.0](https://github.com/Love-Ash/check-my-totals/tree/8be1cdd0205c933bb4bed5faeb63671d5011d5ad/codex-plugins/check-my-totals) | [0.3.0](https://github.com/Love-Ash/check-my-totals/tree/8be1cdd0205c933bb4bed5faeb63671d5011d5ad/plugins/check-my-totals) | Same skills as Claude Code |
| Don't Just Agree | [0.3.0](https://github.com/Love-Ash/dont-just-agree/tree/41b3fc1d934f106fe27b629989e5e895eef5b130/codex-plugins/dont-just-agree) | [0.3.0](https://github.com/Love-Ash/dont-just-agree/tree/41b3fc1d934f106fe27b629989e5e895eef5b130/plugins/dont-just-agree) | Same skill as Claude Code |

Each plugin includes its MIT license. The web packages use the skill text linked above, with a portable manifest, a Minash icon and a shared [privacy notice](chatgpt.md). No edition in these catalogs needs an MCP server.

## Checking files on your computer

Archforge reads local PowerPoint files with the [Archforge command-line tool](https://pypi.org/project/archforge/1.0.0/). In the Python environment you use with Codex or Claude Code, run the following once.

```sh
python -m pip install archforge==1.0.0
archforge --version
```

Ask for a layout check on a specific presentation. For example, try “Check my slides for overlapping text. Show the slide numbers and leave the deck unchanged.” Checks for contrast over photos require rendered slide images.

Check My Totals on Codex uses local Python scripts. The chat application may see command arguments, file paths and results. For the [worked example](https://github.com/Love-Ash/check-my-totals#where-did-20020-go), compare the `amount` column using `order_id`. The sum falls from 475.50 to 275.30. Check what a repeated order ID means before removing either row.

## Rebuild the downloads

Use Python 3.10 or later and local Git checkouts of the three projects with the revisions above, including the Archforge `claude-review` branch. From the catalog root run the following commands, replacing the paths with your checkout locations.

```sh
python tools/build_web.py ../archforge ../check-my-totals ../dont-just-agree
python tools/verify.py
```

To inspect the install sources, open the [Codex catalog](../.agents/plugins/marketplace.json) or the [Claude Code catalog](../.claude-plugin/marketplace.json).
