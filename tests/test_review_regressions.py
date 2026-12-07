"""Controles negativos dos achados da revisão independente de Julian."""
import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'docs/guias-visuais'))
from gerar import render
from validar import validate


class ReviewRegressions(unittest.TestCase):
    def test_generator_and_validator_reject_another_skill_at_same_ref(self):
        data = json.loads((ROOT / 'docs/guias-visuais/conteudo/institutional-records.json').read_text())
        invalid = {**data, 'github': data['github'].rsplit('/', 1)[0] + '/nivel-de-criticidade'}
        with TemporaryDirectory() as directory:
            pdf = Path(directory) / 'guide.pdf'
            render(data, pdf, include_pilot_icon=True)
            validate(pdf, data)
            for operation in (render, lambda config, path: validate(path, config)):
                with self.subTest(operation=operation):
                    with self.assertRaisesRegex(ValueError, 'Skill declarada'):
                        operation(invalid, pdf)

    def catalog_result(self, mutate):
        with TemporaryDirectory() as directory:
            repository = Path(directory) / 'repo'
            shutil.copytree(ROOT, repository, ignore=shutil.ignore_patterns('.git', '__pycache__', 'output'))
            path = repository / 'skills.json'
            catalog = json.loads(path.read_text())
            mutate(catalog)
            path.write_text(json.dumps(catalog))
            return subprocess.run([sys.executable, str(repository / 'tests/validate_catalog.py')], capture_output=True, text=True)

    def test_installed_verified_entry_requires_legacy_reference(self):
        def mutate(catalog):
            skill = next(s for s in catalog['skills'] if s['name'] == 'nivel-de-criticidade')
            skill['visual_identity'].pop('existing_interface_icon')
        result = self.catalog_result(mutate)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Missing required existing interface icon', result.stderr)

    def test_declared_interface_dependency_requires_legacy_reference(self):
        def mutate(catalog):
            catalog['skills'][0]['visual_identity'].pop('existing_interface_icon')
        result = self.catalog_result(mutate)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Missing required existing interface icon', result.stderr)

    def test_uninstalled_candidate_without_legacy_remains_valid(self):
        result = self.catalog_result(lambda catalog: None)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_config_identity_cannot_point_to_another_catalog_entry(self):
        def mutate(catalog):
            catalog['skills'][-1]['visual_identity']['visual_guide_config'] = 'docs/guias-visuais/conteudo/nivel-de-criticidade.json'
        result = self.catalog_result(mutate)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Invalid guide configuration', result.stderr)
