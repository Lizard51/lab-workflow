"""Check the standalone skill package and its documentation links."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\s]+)\)")


def check_package():
    skill_dir, = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
    entrypoint = skill_dir / "SKILL.md"
    source = entrypoint.read_text(encoding="utf-8")
    frontmatter = re.match(r"\A---\n(.*?)\n---\n", source, flags=re.DOTALL)
    if frontmatter is None:
        raise ValueError("SKILL.md is missing YAML frontmatter")
    metadata = yaml.safe_load(frontmatter.group(1))
    if not isinstance(metadata, dict) or metadata.get("name") != skill_dir.name:
        raise ValueError("Skill name must match its directory")
    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Skill description must be a nonempty string")

    interface_path = skill_dir / "agents" / "openai.yaml"
    ui_metadata = yaml.safe_load(interface_path.read_text(encoding="utf-8"))
    interface = ui_metadata.get("interface") if isinstance(ui_metadata, dict) else None
    if not isinstance(interface, dict):
        raise ValueError("agents/openai.yaml must contain interface metadata")
    for field in ("display_name", "short_description", "default_prompt"):
        value = interface.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Missing interface field: {field}")

    if f"${skill_dir.name}" not in interface["default_prompt"]:
        raise ValueError("Default prompt must invoke the installed skill name")
    documents = [*ROOT.glob("*.md"), *ROOT.glob("docs/**/*.md"), *skill_dir.rglob("*.md")]
    for document in documents:
        for href in LINK.findall(document.read_text(encoding="utf-8")):
            url = urlsplit(href)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (document.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                raise ValueError(f"{document.relative_to(ROOT)}: invalid local link {href}")

    print(f"{skill_dir.name}: skill metadata and documentation links passed")


if __name__ == "__main__":
    try:
        check_package()
    except (OSError, ValueError, yaml.YAMLError) as error:
        raise SystemExit(str(error))
