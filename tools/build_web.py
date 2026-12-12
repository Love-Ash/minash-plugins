"""Build the text-only packages from pinned public plugin folders and local artwork."""

import io
import json
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "downloads"
SLIDES = "4a002487db55f7ab0fa5fcccc982ca4d151b5233"
PROMPTS = {
    "archforge": (
        "Review a slide in chat",
        "Our slide title is 'Growth'. The chart shows signups rose from 80 to 100 in May. Suggest a more precise title.",
    ),
    "check-my-totals": (
        "Explain a change in totals",
        "My first list has A 40, B 20 and C 15. The second has A 40 and C 15. Which row explains the difference?",
    ),
    "dont-just-agree": (
        "Check a disputed answer",
        "You said 75% of seats were filled. We filled 9 of 10 seats in one room and 30 of 50 in the other. Was it 75%?",
    ),
}


def read_source(repo, sha, name):
    prefix = f"plugins/{name}/"
    data = subprocess.check_output(["git", "-C", repo, "archive", "--format=zip", sha, prefix])
    with zipfile.ZipFile(io.BytesIO(data)) as src:
        records = {f[len(prefix):]: src.read(f) for f in src.namelist()
                   if f.startswith(prefix) and not f.endswith("/")}
    identity = json.loads(records[".claude-plugin/plugin.json"])
    if identity["name"] != name or identity["license"] != "MIT":
        raise ValueError(f"Unexpected metadata in {repo}")
    return identity, records


def package(name, repo, sha):
    info, files = read_source(repo, sha, name)
    url = f"https://github.com/Love-Ash/{name}"
    base = f"{url}/blob/{sha}/plugins/{name}"
    short, prompt = PROMPTS[name]
    manifest = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": name, "version": info["version"], "description": info["description"],
        "author": info["author"], "homepage": url, "repository": url, "license": "MIT",
        "extensions": {"com.openai": {"interface": {
            "displayName": info["displayName"], "shortDescription": short,
            "longDescription": info["description"], "developerName": "Minjae Kwon",
            "category": "Productivity", "websiteURL": url, "supportURL": url + "/issues",
            "privacyPolicyURL": "https://github.com/Love-Ash/minash-plugins/blob/main/docs/chatgpt.md", "termsOfServiceURL": base + "/LICENSE",
            "logo": "./assets/icon.png", "composerIcon": "./assets/icon.png",
            "defaultPrompt": [prompt],
        }}},
    }
    content = {"LICENSE": files["LICENSE"], "PRIVACY.md": (ROOT / "docs/chatgpt.md").read_bytes()}
    for key, value in files.items():
        if key.startswith("skills/") and key.endswith("/SKILL.md"):
            content[key] = value.replace(b"\r\r\n", b"\n").replace(b"\r\n", b"\n")
    if not any(path.endswith("SKILL.md") for path in content):
        raise ValueError(f"No skills in {name}")
    content["plugin.json"] = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    content["assets/icon.png"] = (ROOT / "docs" / f"{name}.png").read_bytes()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as out:
        for key, value in sorted(content.items()):
            record = zipfile.ZipInfo(key, (2026, 12, 13, 0, 0, 0))
            record.create_system = 3
            record.external_attr = 0o100644 << 16
            out.writestr(record, value, compress_type=zipfile.ZIP_STORED)
    return buf.getvalue()


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("Pass local checkouts of archforge, check-my-totals and dont-just-agree, in order.")
    entries = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text("utf-8"))["plugins"]
    versions = {entry["name"]: entry["source"]["sha"] for entry in entries}
    versions["archforge"] = SLIDES
    WEB.mkdir(exist_ok=True)
    for slug, source in zip(PROMPTS, sys.argv[1:], strict=True):
        data = package(slug, source, versions[slug])
        (WEB / f"{slug}.zip").write_bytes(data)
        print(slug, versions[slug][:10], len(data))
