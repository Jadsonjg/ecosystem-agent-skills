"""Ensaios de sintaxe e integridade do pacote portável da candidata."""
import importlib.util
import json
from tempfile import TemporaryDirectory
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills" / "institutional-records"
spec = importlib.util.spec_from_file_location("identificacao", PACKAGE / "scripts/identificacao.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class InstitutionalRecordsTests(unittest.TestCase):
    def test_sequences_and_versions_remain_independent(self):
        self.assertEqual(module.format_identifier("ABC", "GDEVT", "PLN", 4, "v2.0", "Plano"),
                         "ABC-GDEVT-PLN-004 v2.0 — Plano")
        self.assertEqual(module.format_identifier("ABC", "CODEWEB", "DEL", 1000, "v1.1", "Entrega"),
                         "ABC-CODEWEB-DEL-1000 v1.1 — Entrega")

    def test_rejects_invalid_input(self):
        valid = ["ABC", "GDEVT", "PLN", 4, "v0.1", "Plano"]
        for index, value in ((0, "ábc"), (1, "GD-EVT"), (2, "pLN"), (3, 0), (3, True),
                             (4, "v1"), (4, "v1.2.0"), (5, "Plano\nsegunda linha")):
            with self.subTest(index=index, value=value):
                args = valid.copy()
                args[index] = value
                with self.assertRaises(ValueError):
                    module.format_identifier(*args)

    def test_portable_export_matches_canonical_body(self):
        body = (PACKAGE / "SKILL.md").read_text().split("---", 2)[2].strip()
        self.assertEqual(body, (PACKAGE / "prompt-mestre.md").read_text().strip())

    def test_candidate_reference_is_explicit_and_must_match(self):
        sys.path.insert(0, str(ROOT / "docs/guias-visuais"))
        from gerar import render
        data = json.loads((ROOT / "docs/guias-visuais/conteudo/institutional-records.json").read_text())
        with TemporaryDirectory() as directory:
            pdf = Path(directory) / "candidate.pdf"
            render(data, pdf, include_pilot_icon=True)
            for field, value in (("source_ref", "other"), ("source_ref", "../main"),
                                 ("github", "https://example.org/tree/main/skills/institutional-records")):
                invalid = {**data, field: value}
                with self.subTest(field=field, value=value):
                    with self.assertRaisesRegex(ValueError, "link verificado"):
                        render(invalid, pdf)

    def test_cli_has_no_persistence_side_effect(self):
        result = subprocess.run([sys.executable, str(PACKAGE / "scripts/identificacao.py"),
                                 "ABC", "EXTDOC", "REL", "9", "v0.1", "Relatório"],
                                capture_output=True, text=True, check=True)
        self.assertEqual(result.stdout.strip(), "ABC-EXTDOC-REL-009 v0.1 — Relatório")
