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
        self.check_catalog(text, names)

    def test_catalog_requires_a_contiguous_markdown_table(self):
        header = '| Package | Use for |\n|---|---|'
        row = '| [demo](skills/demo/SKILL.md) | Example |'
        for table in (header + '\n\n' + row, '    ' + header.replace('\n', '\n    ') + '\n    ' + row):
            with self.subTest(table=table), self.assertRaises(AssertionError):
                self.check_catalog('## Skills\n\n' + table + '\n', ['demo'])

    def check_catalog(self, text, names):
        section = text.split('## Skills\n', 1)[1].split('\n## ', 1)[0]
        # Only trim surrounding newlines. Indentation can make a code block,
        # and a blank line in the middle terminates a Markdown table.
        rows = section.strip('\n').splitlines()
        self.assertEqual(rows[:2], ['| Package | Use for |', '|---|---|'])
        links = []
        for row in rows[2:]:
            self.assertTrue(row.startswith('|') and row.endswith('|'), row)
            links.append(row.split('|', 2)[1].strip())
        self.assertCountEqual(links, [f'[{n}](skills/{n}/SKILL.md)' for n in names])
