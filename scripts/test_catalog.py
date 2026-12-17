"""Published repository checks, separate from the reusable scaffold validator."""
from pathlib import Path
import unittest

import validate_skills

ROOT = Path(__file__).resolve().parents[1]


class CatalogTests(unittest.TestCase):
    def test_published_catalog(self):
        names, errors = validate_skills.validate_repository(ROOT)
        self.assertEqual(errors, [])
        self.assertTrue(names)
        text = (ROOT / 'README.md').read_text(encoding='utf-8')
        section = text.split('## Skills\n', 1)[1].split('\n## ', 1)[0]
        rows = [line.strip() for line in section.splitlines() if line.strip()]
        self.assertEqual(rows[:2], ['| Package | Use for |', '|---|---|'])
        links = []
        for row in rows[2:]:
            self.assertTrue(row.startswith('|') and row.endswith('|'), row)
            links.append(row.split('|', 2)[1].strip())
        self.assertCountEqual(links, [f'[{n}](skills/{n}/SKILL.md)' for n in names])
