"""Offline integrity checks for the two catalogs and the three chat downloads."""

import json
import re
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "archforge": {"archforge-pptx-lint"},
    "check-my-totals": {"tabular-analysis", "artifact-checking"},
    "dont-just-agree": {"dont-just-agree"},
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def catalog(path):
    doc = json.loads((ROOT / path).read_text("utf-8"))
    entries = {p["name"]: p["source"] for p in doc["plugins"]}
    require(doc["name"] == "minash" and len(doc["plugins"]) == 3 and entries.keys() == SKILLS.keys(), path)
    for name, source in entries.items():
        if source["source"] == "local":
            require(name == "archforge" and source["path"] == "./plugins/archforge", name)
            continue
        require(source["source"] == "git-subdir" and re.fullmatch("[a-f0-9]{40}", source["sha"]), name)
        require(source["url"] == f"https://github.com/Love-Ash/{name}.git", name)
        folder = "codex-plugins" if path.startswith(".agents") else "plugins"
        require(source["path"].removeprefix("./") == f"{folder}/{name}", name)
    return entries


def inspect_web(name, skills):
    path = ROOT / "downloads" / f"{name}.zip"
    with ZipFile(path) as z:
        expected = {"plugin.json", "assets/icon.png", "LICENSE", "PRIVACY.md"}
        expected.update(f"skills/{skill}/SKILL.md" for skill in skills)
        require(z.testzip() is None and sorted(z.namelist()) == sorted(expected), path)
        data = json.loads(z.read("plugin.json"))
        require(data["name"] == name and data["license"] == "MIT", name)
        require(set(data["extensions"]["com.openai"]) == {"interface"}, name)
        require(z.read("PRIVACY.md") == (ROOT / "docs/chatgpt.md").read_bytes(), path)
        require(z.read("assets/icon.png") == (ROOT / "docs" / f"{name}.png").read_bytes(), path)
        for skill in skills:
            md = z.read(f"skills/{skill}/SKILL.md").decode()
            require(md.startswith(f"---\nname: {skill}\n") and "\ndescription: " in md, skill)
        print(f"{name} {data['version']} · {len(skills)} skill(s)")


def main():
    codex = catalog(".agents/plugins/marketplace.json")
    claude = catalog(".claude-plugin/marketplace.json")
    arch = ROOT / "plugins/archforge"
    manifest = json.loads((arch / ".codex-plugin/plugin.json").read_text("utf-8"))
    require(manifest["name"] == "archforge" and "mcpServers" not in manifest, "Archforge manifest")
    require((arch / "assets/icon.png").read_bytes() == (ROOT / "docs/archforge.png").read_bytes(), "icon")
    for name, skills in SKILLS.items():
        if name != "archforge":
            require(codex[name]["sha"] == claude[name]["sha"], name)
        inspect_web(name, skills)
        for lang in ("README.md", "README.ko.md"):
            text = (ROOT / lang).read_text("utf-8")
            for prefix in ("codex plugin add", "claude plugin install"):
                require(f"{prefix} {name}@minash" in text, lang)
            require(f"/downloads/{name}.zip" in text, lang)
    print("Both catalogs and all downloads passed.")


if __name__ == "__main__":
    main()
