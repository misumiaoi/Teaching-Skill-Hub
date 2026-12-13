"""Validate both course trees without logging student responses."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
JP = ROOT / "jp"


def require(condition, key):
    if not condition:
        raise ValueError(key)


def read(path):
    return path.read_text(encoding="utf-8")


def main():
    subprocess.run([sys.executable, str(ROOT / "en/scripts/hub.py"), "check"], check=True)
    for md in ROOT.rglob("*.md"):
        for href in re.findall(r"\]\(([^)]+)\)", read(md)):
            if href.startswith(("https:", "#")):
                continue
            dest = (md.parent / href.split("#")[0]).resolve()
            require(ROOT in dest.parents and dest.is_file(), (md, href))
    index = json.loads(read(JP / "data/private/index.json"))
    for key, location in index.items():
        path = (ROOT / location).resolve()
        base = ROOT / ("en" if key == "W004" else "jp") / "data/private"
        require(base in path.parents and path.is_file(), key)
        require(json.loads(read(path))["id"] == key, key)
    en = json.loads(read(ROOT / "en/data/private/index.json"))
    require(index["W004"] == "en/" + en["W004"], "W004")
    require(json.loads(read(JP / "templates/observation.json"))["language"] == "ja", "language")
    skills = list((JP / "skills").glob("*/SKILL.md"))
    for path in skills:
        name = path.parent.name
        require(read(path).startswith(f"---\nname: {name}\ndescription: "), name)
        require("$" + name in read(path.parent / "agents/openai.yaml"), name)
        require(f"skills/{name}/SKILL.md" in read(JP / "README.md"), name)
    require(len(skills) >= 11, "missing Japanese skills")
    print(f"jp: {len(skills)} skills, {len(index)} indexed records. Links OK.")


if __name__ == "__main__":
    main()
