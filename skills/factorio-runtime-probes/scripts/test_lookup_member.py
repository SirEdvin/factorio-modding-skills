import copy
import json
import unittest
from lookup_member import lookup, render


class LookupTests(unittest.TestCase):
    def setUp(self):
        self.doc = {'application': 'factorio', 'application_version': 'fixture',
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

    def test_budget_and_complete_json(self):
        record = {'description': 'тест\\n' * 100}
        text = render(record, 10000)
        self.assertEqual(json.loads(text), record)
        with self.assertRaisesRegex(ValueError, 'budget'):
            render(record, len(text.encode()) - 1)


if __name__ == '__main__':
    unittest.main()
