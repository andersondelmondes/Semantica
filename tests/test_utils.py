import unittest

class TestFlattenDictCollision(unittest.TestCase):
    """#1010: flatten_dict silently drops values when a top-level key containing
    the separator collides with a key generated from a nested dict."""

    def test_normal_nested_flattening(self):
        from semantica.utils.helpers import flatten_dict
        self.assertEqual(
            flatten_dict({'a': {'b': 1, 'c': 2}, 'd': 3}),
            {'a.b': 1, 'a.c': 2, 'd': 3},
        )

    def test_deeply_nested(self):
        from semantica.utils.helpers import flatten_dict
        self.assertEqual(
            flatten_dict({'a': {'b': {'c': 1}}}),
            {'a.b.c': 1},
        )

    def test_custom_separator(self):
        from semantica.utils.helpers import flatten_dict
        self.assertEqual(
            flatten_dict({'a': {'b': 1}}, sep='__'),
            {'a__b': 1},
        )

    def test_collision_raises(self):
        from semantica.utils.helpers import flatten_dict
        with self.assertRaises(ValueError) as ctx:
            flatten_dict({'a.b': 1, 'a': {'b': 2}})
        self.assertIn('Key collision', str(ctx.exception))
        self.assertIn('a.b', str(ctx.exception))

    def test_no_collision_when_keys_are_distinct(self):
        from semantica.utils.helpers import flatten_dict
        # Keys that look similar but are actually distinct must not trigger.
        self.assertEqual(
            flatten_dict({'a.b': 1, 'a': {'c': 2}}),
            {'a.b': 1, 'a.c': 2},
        )

    def test_empty_dict(self):
        from semantica.utils.helpers import flatten_dict
        self.assertEqual(flatten_dict({}), {})
