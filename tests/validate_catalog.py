"""Check catalog paths and the Delegation Context compatibility files."""

import json
from pathlib import Path
import re
import yaml
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
catalog = json.loads((ROOT / "skills.json").read_text(encoding="utf-8"))

seen = set()
for skill in catalog["skills"]:
    name = skill["name"]
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or name in seen:
        raise SystemExit(f"Invalid or repeated skill name: {name}")
    seen.add(name)
    spec = ROOT / "skills" / name / "SKILL.md"
    if ROOT / skill["native_spec"] != spec or not spec.is_file():
        raise SystemExit(f"Invalid canonical specification: {name}")
    frontmatter = spec.read_text(encoding="utf-8").split("---", 2)
    if len(frontmatter) != 3 or f"name: {name}" not in frontmatter[1].splitlines():
        raise SystemExit(f"Specification name does not match the catalog: {name}")
    for key in ("canonical_source", "compatibility_export", "validation_report"):
        if key in skill and not (ROOT / skill[key]).is_file():
            raise SystemExit(f"Missing {key}: {skill[key]}")


    # O legado só é obrigatório se a instalação verificada ou a interface o exige.
    assets = spec.parent / "assets"
    interface_path = spec.parent / "agents/openai.yaml"
    interface = (yaml.safe_load(interface_path.read_text(encoding="utf-8")) or {}).get("interface", {}) if interface_path.is_file() else {}
    needs_legacy = (skill.get("native_status") == "installed_verified"
                    or any(interface.get(key) == "assets/icon.svg" for key in ("icon_small", "icon_large")))
    identity = skill.get("visual_identity")
    if needs_legacy and (not identity or not identity.get("existing_interface_icon")):
        raise SystemExit(f"Missing required existing interface icon: {name}")
    if identity:
        if "existing_interface_icon" in identity and (ROOT / identity["existing_interface_icon"] != assets / "icon.svg" or not (assets / "icon.svg").is_file()):
            raise SystemExit(f"Invalid existing interface icon: {name}")
        config = ROOT / identity["visual_guide_config"]
        if config != ROOT / "docs/guias-visuais/conteudo" / f"{name}.json" or not config.is_file():
            raise SystemExit(f"Invalid guide configuration: {name}")
        guide_data = json.loads(config.read_text(encoding="utf-8"))
        if guide_data.get("skill_id") != name or guide_data.get("nome") != skill["display_name"] or guide_data.get("versao") != skill["version"]:
            raise SystemExit(f"Guide identity does not match catalog: {name}")
        if identity["icon_status"] == "pilot":
            color = json.loads(config.read_text(encoding="utf-8"))["cor_institucional"]
            variants = {"icon": color, "icon_negative": "#FFFFFF", "icon_monochrome": "#242424"}
            geometry = set()
            for key, expected_color in variants.items():
                path = ROOT / identity[key]
                if not path.resolve().is_relative_to((assets / "identity").resolve()):
                    raise SystemExit(f"Invalid icon path: {path}")
                svg = ElementTree.parse(path).getroot()
                namespace = "{http://www.w3.org/2000/svg}"
                if (svg.tag != namespace + "svg" or svg.get("viewBox") != "0 0 24 24"
                        or [child.tag for child in svg] != [namespace + "title", namespace + "path"]):
                    raise SystemExit(f"Invalid icon structure: {path}")
                attributes = dict(svg[1].attrib)
                if attributes.pop("stroke", None) != expected_color:
                    raise SystemExit(f"Invalid icon color: {path}")
                geometry.add(tuple(sorted(attributes.items())))
            if len(geometry) != 1:
                raise SystemExit(f"Icon variants differ in geometry: {name}")

discovered = {spec.parent.name for spec in (ROOT / "skills").glob("*/SKILL.md")}
if seen != discovered:
    raise SystemExit(f"Skill directories and catalog differ: {seen ^ discovered}")

delegation = ROOT / "skills" / "delegation-context-skill"
for path in ("SKILL.md", "prompt-mestre.md", "exemplos.md", "agents/openai.yaml", "assets/icon.svg"):
    if (ROOT / path).read_bytes() != (delegation / path).read_bytes():
        raise SystemExit(f"Legacy file differs from the canonical copy: {path}")

body = (delegation / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[2]
export = (delegation / "prompt-mestre.md").read_text(encoding="utf-8")
if body.strip() != export.strip():
    raise SystemExit("Delegation Context prompt export differs from its specification")

print(f"Catalog and compatibility checks passed for {len(seen)} skills.")
