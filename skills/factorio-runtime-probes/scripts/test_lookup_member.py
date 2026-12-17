import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from lookup_member import lookup, render


class LookupTests(unittest.TestCase):
    def setUp(self):
        self.doc: dict = {'application': 'factorio', 'application_version': 'fixture',
                    'stage': 'runtime', 'api_version': 6, 'classes': [
                        {'name': 'Parent', 'attributes': [{'name': 'valid', 'description': 'fixture only'}]},
                        {'name': 'Child', 'parent': 'Parent', 'methods': [{'name': 'probe', 'parameters': []}]}]}

    def test_inheritance(self):
        self.assertEqual(lookup(self.doc, 'Child', 'valid')['declared_class'], 'Parent')

    def test_direct_method(self):
        self.assertEqual(lookup(self.doc, 'Child', 'probe')['kind'], 'methods')

    def test_absence(self):
        with self.assertRaisesRegex(ValueError, 'not found'):
            lookup(self.doc, 'Child', 'missing')

    def test_wrong_schema_or_stage(self):
        for field, value in [('api_version', 5), ('stage', 'prototype'), ('application', 'other')]:
            doc = copy.deepcopy(self.doc)
            doc[field] = value
            with self.assertRaises(ValueError):
                lookup(doc, 'Child', 'probe')

    def test_cycle(self):
        self.doc['classes'][0]['parent'] = 'Child'
        with self.assertRaisesRegex(ValueError, 'Cyclic'):
            lookup(self.doc, 'Child', 'missing')

    def test_unknown_class(self):
        with self.assertRaises(KeyError):
            lookup(self.doc, 'Unknown', 'valid')

    def cli(self, raw, *options, encoding='utf-8'):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / 'runtime-api.json'
            path.write_text(raw, encoding='utf-8')
            return subprocess.run([sys.executable, '-B', str(Path(__file__).with_name('lookup_member.py')),
                                   str(path), 'Child', 'probe', *options], capture_output=True,
                                  env=dict(os.environ, PYTHONIOENCODING=encoding))

    def test_explicit_kind_and_inherited_collision(self):
        self.doc['classes'][0]['operators'] = [{'name': 'probe'}, {'name': 'length'}]
        self.assertEqual(lookup(self.doc, 'Child', 'probe')['kind'], 'methods')
        self.assertEqual(lookup(self.doc, 'Child', 'length', 'operator')['declared_class'], 'Parent')
        result = self.cli(json.dumps(self.doc), '--kind', 'operator')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['kind'], 'operators')
        self.assertEqual(self.cli(json.dumps(self.doc), '--kind', 'attribute').returncode, 2)

    def test_cycle_even_after_hit(self):
        self.doc['classes'][0]['parent'] = 'Child'
        for member in ('probe', 'valid'):
            with self.assertRaisesRegex(ValueError, 'Cyclic'):
                lookup(self.doc, 'Child', member)

    def test_invalid_snapshots_fail_cleanly(self):
        raw = json.dumps(self.doc)
        for bad in ['[]', raw[:-1] + ', "stage":"runtime"}', raw[:-1] + ', "ignored":NaN}',
                    raw.replace('"fixture"', '""'), raw.replace('"Parent"', '"Child"', 1),
                    raw.replace('"probe"', '"probe", "bad":Infinity'),
                    raw.replace('"methods": [', '"methods": [{"name":"probe"}, '),
                    raw.replace('"methods": [', '"methods": [null, ')]:
            with self.subTest(bad=bad):
                result = self.cli(bad)
                self.assertEqual((result.returncode, result.stdout), (2, b''))
                self.assertLess(len(result.stderr), 200)

    def test_stdout_budget_is_utf8_including_newline(self):
        self.doc['classes'][1]['methods'][0]['description'] = 'тест'
        raw = json.dumps(self.doc)
        expected = render(lookup(self.doc, 'Child', 'probe'), 1000).encode('utf-8')
        result = self.cli(raw, '--max-bytes', str(len(expected)), encoding='utf-16')
        self.assertEqual(result.stdout, expected)
        result = self.cli(raw, '--max-bytes', str(len(expected) - 1), encoding='utf-16')
        self.assertEqual((result.returncode, result.stdout), (2, b''))

    def test_budget_and_complete_json(self):
        record = {'description': 'тест\\n' * 100}
        text = render(record, 10000)
        self.assertEqual(json.loads(text), record)
        with self.assertRaisesRegex(ValueError, 'budget'):
            render(record, len(text.encode()) - 1)


if __name__ == '__main__':
    unittest.main()
