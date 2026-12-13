"""Local retrieval, validation and an isolated export of teaching skills."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = ROOT / "data/private"
DIMS = {"L": "listening", "S": "speaking", "R": "reading", "W": "writing"}


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def records():
    index = json.loads(read(PRIVATE / "index.json"))
    items = {}
    for key, path in index.items():
        check(re.fullmatch(r"[LSRW][0-9]{3}", key), key)
        base = f"data/private/{DIMS[key[0]]}/{key}"
        check(path == base + ".json", key)
        item = json.loads(read(path))
        check(item["id"] == key and item["dim"] == DIMS[key[0]], key)
        for field in ("title", "kind", "source", "obs", "next", "review"):
            check(item[field].strip(), key + field)
        check(item["training"] == "excluded", key + " training scope")
        for field, ext in (("raw", ".txt"), ("notes", ".md")):
            if field in item:
                check(item[field] == base + ext and read(item[field]).strip(), key)
        check((item["kind"] == "原文") == ("raw" in item), key)
        items[key] = item
    check(set(index.values()) == {str(p.relative_to(ROOT).as_posix())
          for p in PRIVATE.glob("*/*.json")}, "index mismatch")
    check({v["dim"] for v in items.values()} == set(DIMS.values()), "dimensions")
    return items


def validate_skills():
    skills = {}
    for path in sorted(ROOT.glob("skills/*/SKILL.md")):
        name = path.parent.name
        content = read(path)
        check(content.startswith(f"---\nname: {name}\ndescription: "), name)
        check("TODO" not in content and "\n---\n#" in content, name)
        meta = path.parent / "agents/openai.yaml"
        check("$" + name in read(meta), name)
        skills[name] = [path, meta]
    cases = json.loads(read("evaluations/synthetic.json"))
    check(len({c["id"] for c in cases}) == len(cases), "duplicate evaluation")
    check(skills and {c["skill"] for c in cases} == set(skills), "coverage")
    for case in cases:
        check(case["prompt"] and case["expect"] and case["reject"], case["id"])
    return skills, cases


def export(target, skills):
    target = target.resolve()
    check(not target.exists() and ROOT.parent not in target.parents, "choose a new external directory")
    paths = [p for pair in skills.values() for p in pair]
    paths.append(ROOT / "evaluations/synthetic.json")
    for path in paths:
        check(path.resolve() == path, "unexpected symlink")
        check(not re.search(r"data/private|\b[LSRW]\d{3}\b", read(path)), str(path))
    target.mkdir(parents=True)
    for path in paths:
        out = target / path.relative_to(ROOT)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(path.read_bytes())
    print(f"{len(paths)} files for manual review. No Git history.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["check", "show", "list", "export"])
    parser.add_argument("value", nargs="?")
    args = parser.parse_args()
    if args.action == "export":
        if not args.value:
            parser.error("missing destination")
        return export(Path(args.value), validate_skills()[0])
    items = records()
    if args.action == "check":
        skills, cases = validate_skills()
        for path in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", read(path)):
                if not link.startswith(("https:", "#")):
                    check((path.parent / link.split("#")[0]).is_file(), link)
        print(f"{len(skills)} skills, {len(items)} records, {len(cases)} synthetic cases")
    elif args.action == "list":
        if args.value and args.value not in DIMS.values():
            parser.error("unknown dimension")
        for key, item in items.items():
            if not args.value or item["dim"] == args.value:
                print(key, item["title"], item["kind"])
    else:
        if args.value not in items:
            parser.error("unknown case ID")
        item = items[args.value]
        print(json.dumps(item, ensure_ascii=False, indent=2))
        for field in ("raw", "notes"):
            if field in item:
                print(field, read(item[field]), sep="\n")


if __name__ == "__main__":
    main()
