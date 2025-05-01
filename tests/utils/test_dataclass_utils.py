from dataclasses import dataclass
from unittest import TestCase

from {{new_application}}.utils import dataclass_utils as under_test


@dataclass
class SomeSampleClass:
    x: int
    y: str
    z: dict = None


class NotADataClass(object):
    pass


class DataclassUtilsTest(TestCase):
    def test__filter_dict__given_dataclass_and_dict__returns_filtered_dict(self):
        test_input = {'a': 1, 'b': 2, 'c': 3, 'x': 10, 'y': 'hi', 'z': {}}
        expected = {'x': 10, 'y': 'hi', 'z': {}}
        actual = under_test.filter_dict(SomeSampleClass, test_input)
        self.assertEqual(expected, actual)

    def test__filter_dict__given_dataclass_and_null__returns_empty_dict(self):
        actual = under_test.filter_dict(SomeSampleClass, None)
        self.assertIsNone(actual)

    def test__filter_dict__given_non_dataclass__raises_type_error(self):
        def testeroni(klass):
            with self.assertRaises(TypeError):
                under_test.filter_dict(klass, {'hi': 'Hello'})

        testeroni('hi')
        testeroni(NotADataClass)
