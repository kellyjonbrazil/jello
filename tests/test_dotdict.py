#!/usr/bin/env python3

import copy
import json
import pickle
import unittest
from jello.dotdict import DotDict, MissingKeyError, to_dotdict


class MyTests(unittest.TestCase):

    def setUp(self):
        self.data = {'a': [[{'b': 1}]], 'x': {'y': 2}, 'items': 5, 'empty': 'e'}
        self.d = to_dotdict(self.data)

    def test_dot_notation_any_depth(self):
        self.assertEqual(2, self.d.x.y)
        self.assertEqual(1, self.d.a[0][0].b)
        self.assertEqual(1, to_dotdict([[{'b': 1}]])[0][0].b)

    def test_is_a_dict(self):
        """
        Test that the data is in the dict itself: json.dumps, repr and ==
        work as for a dict
        """
        self.assertIsInstance(self.d, dict)
        self.assertEqual(json.dumps(self.data), json.dumps(self.d))
        self.assertEqual("{'y': 2}", repr(self.d.x))
        self.assertEqual(self.data, self.d)
        self.assertEqual({'y': 2, 'z': 3}, {**self.d.x, 'z': 3})

    def test_input_not_changed(self):
        to_dotdict(self.data)
        self.assertIs(type(self.data['a'][0][0]), dict)
        self.assertIs(type(self.data['x']), dict)

    def test_dict_methods(self):
        """
        Test that dict method names are the methods, and other names are keys
        """
        self.assertEqual(['a', 'x', 'items', 'empty'], list(self.d.keys()))
        self.assertTrue(callable(self.d.items))
        self.assertEqual(5, self.d['items'])
        self.assertEqual('e', self.d.empty)

    def test_missing_key(self):
        with self.assertRaises(KeyError):
            self.d.nope
        with self.assertRaises(AttributeError):
            self.d.nope
        self.assertEqual(0, getattr(self.d, 'nope', 0))
        self.assertFalse(hasattr(self.d, 'nope'))
        self.assertEqual("'nope' is not a key. Use .get('nope') to get None for a missing key",
                         str(MissingKeyError('nope')))

    def test_set_and_delete(self):
        self.d.new = 1
        self.assertEqual(1, self.d['new'])
        del self.d.new
        self.assertNotIn('new', self.d)
        with self.assertRaises(KeyError):
            del self.d.new
        with self.assertRaises(AttributeError):
            self.d.items = 1

    def test_delete_dict_method_name(self):
        with self.assertRaises(AttributeError):
            del self.d.items
        self.assertEqual(5, self.d['items'])
        del self.d['items']
        self.assertNotIn('items', self.d)
        self.assertTrue(callable(self.d.items))

    def test_copy(self):
        self.assertIsInstance(self.d.copy(), DotDict)
        self.assertEqual(2, copy.copy(self.d).x.y)
        self.assertEqual(2, copy.deepcopy(self.d).x.y)
        self.assertEqual(2, pickle.loads(pickle.dumps(self.d)).x.y)

    def test_to_dict(self):
        """
        Test toDict(), kept from DotMap: plain dicts and lists at any depth
        """
        plain = self.d.toDict()
        self.assertIs(type(plain), dict)
        self.assertIs(type(plain['a'][0][0]), dict)
        self.assertEqual(self.data, plain)

    def test_dotmap_import(self):
        """
        Test that jello.dotmap.DotMap still imports, as jellex <= 0.5.7 needs it
        """
        from jello.dotmap import DotMap
        self.assertIs(DotDict, DotMap)
        self.assertIsInstance(self.d, DotMap)


if __name__ == '__main__':
    unittest.main()
