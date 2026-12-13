"""Unified bilingual CLI for Teaching-Skill-Hub: check, list, show, and clean public export."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EN_ROOT = ROOT / "en"
JP_ROOT = ROOT / "jp"
DIMS = {"L": "listening", "S": "speaking", "R": "reading", "W": "writing"}

PRIVACY_PATTERNS = [
    ("private_path", re.compile(r"data/private")),
    ("case_id", re.compile(r"\b(?:JP-)?[LSRW]\d{3}\b")),
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("phone", re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")),
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def scan_public_text(path: Path, text: str):
    for label, pattern in PRIVACY_PATTERNS:
        match = pattern.search(text)
        require(not match, f"privacy leak ({label}) in {path.relative_to(ROOT)}: {match.group(0) if match else ''}")


def validate_module_skills(module_root: Path, require_listed_in: Path | None = None):
    skills = {}
    readme_text = read(require_listed_in) if require_listed_in else None
    for skill_md in sorted((module_root / "skills").glob("*/SKILL.md")):
        name = skill_md.parent.name
        content = read(skill_md)
        require(content.startswith(f"---\nname: {name}\ndescription: "), f"{skill_md}: invalid frontmatter")
        require("TODO" not in content and "\n---\n#" in content, f"{skill_md}: incomplete skill body")
        scan_public_text(skill_md, content)

        yaml_path = skill_md.parent / "agents/openai.yaml"
        require(yaml_path.is_file(), f"{yaml_path}: missing openai.yaml")
        yaml_text = read(yaml_path)
        require(f"${name}" in yaml_text, f"{yaml_path}: missing ${name}")
        for field in ("display_name:", "short_description:", "default_prompt:"):
            require(field in yaml_text, f"{yaml_path}: missing {field}")
        scan_public_text(yaml_path, yaml_text)

        if readme_text is not None:
            require(f"skills/{name}/SKILL.md" in readme_text, f"{require_listed_in}: unlisted skill {name}")
        skills[name] = (skill_md, yaml_path)

    eval_path = module_root / "evaluations/synthetic.json"
    require(eval_path.is_file(), f"{eval_path}: missing synthetic evaluations")
    eval_text = read(eval_path)
    scan_public_text(eval_path, eval_text)
    cases = json.loads(eval_text)
    require(len({c["id"] for c in cases}) == len(cases), f"{eval_path}: duplicate case id")
    require(skills and {c["skill"] for c in cases} == set(skills), f"{eval_path}: skill coverage mismatch")
    for case in cases:
        require(
            case.get("prompt") and case.get("expect") and case.get("reject"),
            f"{eval_path}: incomplete case {case.get('id')}",
        )
    return skills, cases


def load_en_records():
    index = json.loads(read(EN_ROOT / "data/private/index.json"))
    items = {}
    for key, rel in index.items():
        path = (EN_ROOT / rel).resolve()
        require(path.is_file(), f"en missing {key}")
        items[key] = (path, json.loads(read(path)))
    return items


def load_jp_records(validate: bool = False):
    index_path = JP_ROOT / "data/private/index.json"
    index = json.loads(read(index_path))
    en_index = json.loads(read(EN_ROOT / "data/private/index.json"))
    items = {}
    jp_local_paths = set()

    for key, location in index.items():
        path = (ROOT / location).resolve()
        if key == "W004":
            if validate:
                require(location == "en/" + en_index["W004"], "jp W004 mismatch with en index")
                require((EN_ROOT / "data/private").resolve() in path.parents and path.is_file(), "W004 path")
            data = json.loads(read(path))
            if validate:
                require(data["id"] == "W004" and data.get("training") == "excluded", "W004 data")
            items[key] = (path, data)
            continue

        if validate:
            match = re.fullmatch(r"JP-([LSRW])[0-9]{3}", key)
            require(match is not None, f"invalid jp case id: {key}")
            dim = DIMS[match.group(1)]
            expected = f"jp/data/private/{dim}/{key}.json"
            require(location == expected, f"{key}: expected {expected}, got {location}")
            require((JP_ROOT / "data/private").resolve() in path.parents and path.is_file(), f"{key}: missing file")

        data = json.loads(read(path))
        if validate:
            require(data.get("id") == key, f"{key}: id mismatch")
            require(data.get("language") == "ja", f"{key}: language must be ja")
            require(data.get("dimension") == DIMS[key[3]], f"{key}: dimension mismatch")
            require(data.get("training") == "excluded", f"{key}: training must be excluded")
            for field in ("subject", "source", "task_type", "review"):
                require(isinstance(data.get(field), str) and data[field].strip(), f"{key}: empty {field}")
        jp_local_paths.add(path.relative_to(ROOT).as_posix())
        items[key] = (path, data)

    if validate:
        actual_local = {
            p.relative_to(ROOT).as_posix()
            for p in (JP_ROOT / "data/private").glob("*/*.json")
        }
        require(jp_local_paths == actual_local, f"jp index mismatch: indexed={jp_local_paths} actual={actual_local}")
        tpl = json.loads(read(JP_ROOT / "templates/observation.json"))
        require(tpl.get("language") == "ja" and tpl.get("training") == "excluded", "jp observation template")
    return items


def check_links():
    link_re = re.compile(r"\]\(([^)]+)\)")
    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        for href in link_re.findall(read(md)):
            if href.startswith(("https:", "http:", "mailto:", "#")):
                continue
            dest = (md.parent / href.split("#")[0]).resolve()
            require(ROOT in dest.parents and dest.is_file(), f"broken link in {md.relative_to(ROOT)}: {href}")


def run_check():
    subprocess.run([sys.executable, str(EN_ROOT / "scripts/hub.py"), "check"], check=True)
    check_links()
    en_skills, en_cases = validate_module_skills(EN_ROOT)
    jp_skills, jp_cases = validate_module_skills(JP_ROOT, require_listed_in=JP_ROOT / "README.md")
    jp_records = load_jp_records(validate=True)
    require(len(jp_skills) >= 11, "missing Japanese skills")
    print(
        f"jp: {len(jp_skills)} skills, {len(jp_records)} indexed records, "
        f"{len(jp_cases)} synthetic cases. Privacy & links OK."
    )
    return en_skills, jp_skills, en_cases, jp_cases


def build_public_readme(lang: str, en_skills: dict, jp_skills: dict) -> str:
    lines = [
        "# Teaching-Skill-Hub (Public Export)",
        "",
        "A bilingual (English & Japanese) language-teaching skill hub built from classroom diagnostic methodology.",
        "This export contains only public skill definitions, routing metadata, templates, and synthetic evaluations.",
        "All private classroom records and Git history are excluded.",
        "",
    ]
    if lang in ("all", "en"):
        lines.append("## English Skills (`en/`)")
        lines.append("")
        for name in sorted(en_skills):
            lines.append(f"- [`{name}`](en/skills/{name}/SKILL.md)")
        lines.append("")
        lines.append("- Synthetic evaluation suite: [en/evaluations/synthetic.json](en/evaluations/synthetic.json)")
        lines.append("")
    if lang in ("all", "jp"):
        lines.append("## Japanese Skills (`jp/`)")
        lines.append("")
        for name in sorted(jp_skills):
            lines.append(f"- [`{name}`](jp/skills/{name}/SKILL.md)")
        lines.append("")
        lines.append("- Observation template: [jp/templates/observation.json](jp/templates/observation.json)")
        lines.append("- Synthetic evaluation suite: [jp/evaluations/synthetic.json](jp/evaluations/synthetic.json)")
        lines.append("")
    return "\n".join(lines)


def run_export(target: Path, lang: str):
    target = target.resolve()
    require(not target.exists(), f"destination already exists: {target}")
    require(ROOT not in target.parents and target != ROOT, "choose a new directory outside this repository")

    en_skills, en_cases = validate_module_skills(EN_ROOT)
    jp_skills, jp_cases = validate_module_skills(JP_ROOT, require_listed_in=JP_ROOT / "README.md")

    files = []
    if lang in ("all", "en"):
        for pair in en_skills.values():
            files.extend(pair)
        files.append(EN_ROOT / "evaluations/synthetic.json")
    if lang in ("all", "jp"):
        for pair in jp_skills.values():
            files.extend(pair)
        files.append(JP_ROOT / "evaluations/synthetic.json")
        files.append(JP_ROOT / "templates/observation.json")

    for src in files:
        require(src.resolve() == src and not src.is_symlink(), f"unexpected symlink: {src}")
        scan_public_text(src, read(src))

    target.mkdir(parents=True)
    for src in files:
        out = target / src.relative_to(ROOT)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(src.read_bytes())

    public_readme = build_public_readme(lang, en_skills, jp_skills)
    readme_out = target / "README.md"
    readme_out.write_text(public_readme, encoding="utf-8")
    for label, pattern in PRIVACY_PATTERNS:
        require(not pattern.search(public_readme), f"privacy leak ({label}) in generated README")

    print(
        f"Exported {len(files) + 1} clean public files (lang={lang}) to {target}. "
        "No private data, no Git history."
    )


def run_list(lang: str, dim: str | None):
    if dim and dim not in DIMS.values():
        raise SystemExit(f"unknown dimension: {dim}")
    if lang in ("all", "en"):
        for key, (_, item) in load_en_records().items():
            if not dim or item["dim"] == dim:
                print(f"[en] {key:7s} {item['dim']:9s} {item['title']} ({item['kind']})")
    if lang in ("all", "jp"):
        for key, (_, item) in load_jp_records().items():
            rec_dim = item.get("dimension") or item.get("dim")
            title = item.get("task_type") or item.get("title")
            if not dim or rec_dim == dim:
                print(f"[jp] {key:7s} {rec_dim:9s} {title}")


def run_show(case_id: str):
    en_items = load_en_records()
    jp_items = load_jp_records()
    if case_id in jp_items and case_id != "W004":
        _, item = jp_items[case_id]
        print(json.dumps(item, ensure_ascii=False, indent=2))
        return
    if case_id in en_items:
        _, item = en_items[case_id]
        print(json.dumps(item, ensure_ascii=False, indent=2))
        for field in ("raw", "notes"):
            if field in item:
                print(f"\n--- {field} ---")
                print(read(EN_ROOT / item[field]))
        return
    raise SystemExit(f"unknown case ID: {case_id}")


def main():
    parser = argparse.ArgumentParser(description="Teaching-Skill-Hub unified bilingual CLI")
    sub = parser.add_subparsers(dest="action", required=True)

    sub.add_parser("check", help="Validate en/ and jp/ modules, links, evaluations, and privacy boundaries")

    p_list = sub.add_parser("list", help="List private classroom case records")
    p_list.add_argument("--lang", choices=["all", "en", "jp"], default="all")
    p_list.add_argument("dimension", nargs="?", help="Optional dimension filter: listening/speaking/reading/writing")

    p_show = sub.add_parser("show", help="Show a private classroom case by ID (e.g., W001 or JP-W001)")
    p_show.add_argument("case_id")

    p_export = sub.add_parser("export", help="Export clean public skills and evaluations without private data")
    p_export.add_argument("target", type=Path, help="Non-existent directory outside this repo")
    p_export.add_argument("--lang", choices=["all", "en", "jp"], default="all")

    args = parser.parse_args()
    if args.action == "check":
        run_check()
    elif args.action == "list":
        run_list(args.lang, args.dimension)
    elif args.action == "show":
        run_show(args.case_id)
    elif args.action == "export":
        run_export(args.target, args.lang)


if __name__ == "__main__":
    main()
