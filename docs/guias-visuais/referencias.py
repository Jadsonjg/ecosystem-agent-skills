"""Associação entre a identidade declarada do guia e sua pasta de referência."""
import re
from urllib.parse import urlparse


def validate_skill_reference(data):
    skill_id = data.get("skill_id")
    ref = data.get("source_ref", "main")
    url = urlparse(data.get("github", ""))
    if (not isinstance(skill_id, str)
            or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill_id)
            or not isinstance(ref, str) or not ref or "/" in ref or ref in {".", ".."}
            or url.scheme != "https" or url.netloc != "github.com"
            or url.path != f"/Jadsonjg/ecosystem-agent-skills/tree/{ref}/skills/{skill_id}"
            or url.query or url.fragment):
        raise ValueError("Use o link verificado da pasta da Skill declarada no guia.")
    return skill_id
