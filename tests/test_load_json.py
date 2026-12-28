#!/usr/bin/env python3

import json
import unittest
from jello.lib import load_json


class MyTests(unittest.TestCase):
    pretty_json =  '''\
{
    "foo": 1,
    "bar": 2,
    "baz": 3
}'''

    compact_json = '''{"foo": 1,"bar": 2,"baz": 3}'''

    json_lines = '''\
{"foo": 1,"bar": 2,"baz": 3}
{"foo": 4,"bar": 5,"baz": 6}
{"foo": 7,"bar": 8,"baz": 9}'''

    json_lines_extra_spaces = '''\
     
{"foo": 1,"bar": 2,"baz": 3}

{"foo": 4,"bar": 5,"baz": 6}
          
{"foo": 7,"bar": 8,"baz": 9}
     
    '''

    def test_load_pretty_json(self):
        """
        Test with pretty JSON
        """
        expected = {'foo': 1, 'bar': 2, 'baz': 3}
        self.assertEqual(load_json(self.pretty_json), expected)

    def test_load_compact_json(self):
        """
        Test with compact JSON
        """
        expected = {'foo': 1, 'bar': 2, 'baz': 3}
        self.assertEqual(load_json(self.compact_json), expected)

    def test_load_json_lines(self):
        """
        Test with JSON Lines
        """
        expected = [{'foo': 1, 'bar': 2, 'baz': 3}, {'foo': 4, 'bar': 5, 'baz': 6}, {'foo': 7, 'bar': 8, 'baz': 9}]
        self.assertEqual(load_json(self.json_lines), expected)

    def test_load_json_lines_with_unicode_separators_in_strings(self):
        for separator in ('\u0085', '\u2028', '\u2029'):
            with self.subTest(separator=separator):
                data = '{"text":"a' + separator + 'b"}\n{"text":"c"}'
                expected = [{'text': 'a' + separator + 'b'}, {'text': 'c'}]
                self.assertEqual(load_json(data), expected)

    def test_load_json_text_sequence(self):
        data = '\x1e{"a":1}\n\x1e{"a":2}\n'
        self.assertEqual(load_json(data), [{'a': 1}, {'a': 2}])

    def test_load_json_lines_with_extra_whitespace(self):
        """
        Test with JSON Lines with extra blank lines and whitespace
        """
        expected = [{'foo': 1, 'bar': 2, 'baz': 3}, {'foo': 4, 'bar': 5, 'baz': 6}, {'foo': 7, 'bar': 8, 'baz': 9}]
        self.assertEqual(load_json(self.json_lines_extra_spaces), expected)

    def test_load_consecutive_json(self):
        expected = [{'a': 1}, {'a': [2, 3]}]
        for data in (
            '{"a":1}{"a":[2,3]}',
            '{"a":1} {"a":[2,3]}\n',
            '{\n  "a": 1\n}\n{\n  "a": [\n    2,\n    3\n  ]\n}\n',
            '{\r\n  "a": 1\r\n}\r\n\r\n{\r\n  "a": [2, 3]\r\n}\r\n',
            '\x1e{\n  "a": 1\n}\n\x1e{\n  "a": [2, 3]\n}\n',
            b'{\n  "a": 1\n}\n{\n  "a": [2, 3]\n}\n',
        ):
            with self.subTest(data=data):
                self.assertEqual(load_json(data), expected)

    def test_load_consecutive_json_other_types(self):
        self.assertEqual(load_json('[1][2]\n"a b" 3 null'), [[1], [2], 'a b', 3, None])

    def test_load_consecutive_json_unicode_separators_in_strings(self):
        data = '{\n"a":"x\u2028y"}\n{\n"a":"\u0085"}'
        self.assertEqual(load_json(data), [{'a': 'x\u2028y'}, {'a': '\u0085'}])

    def test_load_invalid_json_raises_original_exception(self):
        for data in ('{"a":1},{"a":2}', '{"a":1}{"a":', '{"a":1} x', '2024-01-02', '01', '"a""b"', '1true'):
            with self.subTest(data=data):
                with self.assertRaises(json.JSONDecodeError) as original:
                    json.loads(data)
                with self.assertRaises(json.JSONDecodeError) as raised:
                    load_json(data)
                self.assertEqual(str(raised.exception), str(original.exception))


if __name__ == '__main__':
    unittest.main()
