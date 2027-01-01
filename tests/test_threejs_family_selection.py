import json
import re
import tempfile
import unittest
from pathlib import Path

from ai_rules.catalog import load_catalog
from ai_rules.interactive import build_capability_choices
from ai_rules.profiles import load_profiles
from ai_rules.release.bundles import export_git_ref
from ai_rules.release.latest import git, snapshot_working_tree
from ai_rules.release.threejs import ThreejsEntries

ROOT = Path(__file__).resolve().parents[1]


class SingleThreejsFamilyTests(unittest.TestCase):
    METHODS = {s['name'] for s in json.loads((ROOT / 'src/ai_rules/verification/data/threejs_inventory.json').read_text())['skills']}
    INDEXES = ('skills/threejs-skills/references/specialists.md',
               'skills/andino-workflow/references/threejs-specialists.md')

    def test_menu_offers_one_family_instead_of_internal_methods(self):
        catalog = load_catalog()
        choices = build_capability_choices(catalog.capabilities)
        names = {c.value for c in choices}
        members = {s['name'] for s in json.loads((ROOT / 'src/ai_rules/verification/data/threejs_inventory.json').read_text())['skills']}
        self.assertIn('threejs-skills', names)
        self.assertFalse(names & members)
        self.assertEqual(8, len(names))

    def test_profile_installs_one_family_alongside_workflow_dependencies(self):
        catalog = load_catalog()
        profile = load_profiles(catalog).require('threejs')
        self.assertEqual({'threejs-skills', 'andino-workflow', 'focus', 'search-first'}, set(profile.capabilities))
        self.assertEqual(8, len(load_profiles(catalog).require('everything').capabilities))

    def test_installer_source_exports_all_methods_in_one_discoverable_package(self):
        capability = load_catalog().require_capability('threejs-skills')
        inventory = json.loads((ROOT / 'src/ai_rules/verification/data/threejs_inventory.json').read_text())
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / 'installed' / 'threejs-skills'
            # Use the same working-tree snapshot as setup, including uncommitted methods.
            store = Path(temporary) / 'source'
            store.mkdir()
            git(store, 'init', '--bare')
            revision = snapshot_working_tree(store, ROOT)
            export_git_ref(revision, target, store, subpath=capability.source['subpath'])
            plan = ThreejsEntries(target, target.parent, Path(temporary) / 'state')
            plan.apply()
            self.assertEqual(self.METHODS, {entry.name for entry in plan.desired})
            for entry in plan.desired:
                body = (entry / 'SKILL.md').read_text(encoding='utf-8')
                self.assertIn(f'name: {entry.name}\n', body)
                link = re.search(r'\]\(([^)]+/GUIDE\.md)\)', body)[1]
                self.assertEqual(target / 'skills' / entry.name / 'GUIDE.md', (entry / link).resolve())
            self.assertEqual(['SKILL.md'], [p.relative_to(target).as_posix() for p in target.rglob('SKILL.md')])
            self.assertEqual(len(inventory['skills']), len(list(target.glob('skills/*/GUIDE.md'))))
            for member in inventory['skills']:
                folder = target / 'skills' / member['name']
                for item in member['files']:
                    self.assertTrue((folder / item.get('runtime_path', item['path'])).is_file(), (member['name'], item['path']))

    def test_named_methods_exist(self):
        pattern = re.compile(r'`\$?((?:threejs|nixie-fx)-[a-z0-9-]+)`')
        for rel in ('skills/threejs-skills/SKILL.md', 'skills/threejs-skills/README.md', *self.INDEXES):
            named = set(pattern.findall((ROOT / rel).read_text(encoding='utf-8')))
            self.assertEqual(set(), named - self.METHODS - {'threejs-skills'}, rel)

    def test_every_method_is_indexed(self):
        for rel in self.INDEXES:
            text = (ROOT / rel).read_text(encoding='utf-8')
            self.assertEqual(set(), {m for m in self.METHODS if f'`{m}`' not in text and f'[{m}]' not in text}, rel)

    def test_root_table_reference_paths_exist(self):
        text = (ROOT / 'skills/threejs-skills/SKILL.md').read_text(encoding='utf-8')
        family = ROOT / 'skills/threejs-skills/skills'
        for row in (line for line in text.splitlines() if line.startswith('| ')):
            methods = re.findall(r'`((?:threejs|nixie-fx)-[a-z0-9-]+)`', row)
            for path in re.findall(r'`((?:references|assets|examples)/[^`]+)`', row):
                self.assertTrue(any((family / m / path).is_file() for m in methods), (row[:50], path))

    def test_every_mengto_adapted_method_is_in_the_root_table(self):
        text = (ROOT / 'skills/threejs-skills/SKILL.md').read_text(encoding='utf-8')
        inventory = json.loads((ROOT / 'src/ai_rules/verification/data/threejs_inventory.json').read_text())
        adapted = {s['name'] for s in inventory['skills']
                   if 'mengto-skills' in s['license_notices']}
        self.assertEqual(113, len(adapted))
        self.assertEqual(set(), {m for m in adapted if f'`{m}`' not in text})

    def test_family_license_names_every_method_that_carries_a_notice(self):
        text = (ROOT / 'skills/threejs-skills/references/license.md').read_text(encoding='utf-8')
        inventory = json.loads((ROOT / 'src/ai_rules/verification/data/threejs_inventory.json').read_text(encoding='utf-8'))
        noticed = {s['name'] for s in inventory['skills'] if s['license_notices']}
        self.assertEqual(set(), {m for m in noticed
                                 if not re.search(rf'(?m)^### {m}$|`{m}`|`skills/{m}/', text)})

    def test_root_contract_requires_target_and_selection_record(self):
        text = (ROOT / 'skills/threejs-skills/SKILL.md').read_text(encoding='utf-8')
        for literal in ('## Selection record', 'Target: stylized | photoreal', 'Renderer: WebGL | WebGPU',
                        'Selected:', 'Not needed:', '`threejs-realism-director`', 'read in full'):
            self.assertIn(literal, text)
